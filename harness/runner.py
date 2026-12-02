"""Minimal harness runner — Week 1 smoke-test path + full matrix.

Acceptance (Week 1 / 1.12):
  python -m harness.runner --evalset=placeholder --models=m1 --condition=c2
  writes baselines/results/smoke/scores.json

B1 (while founder gate open): --mode=smoke --models=all produces
  3 items × 2 adapters × 2 conditions × 2 runs = 24-row scores.json
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

from harness.adapters.anthropic_adapter import AnthropicAdapter
from harness.adapters.openai_adapter import OpenAIAdapter

def verify_retriever_seal(seal: dict[str, Any], config_path: Path = Path("docs/retriever_config.yaml")) -> tuple[bool, str]:
    """ADR-006: return (ok, message). Pure — unit-testable without subprocess."""
    import hashlib
    sealed_hash = seal.get("retriever_config_sha256")
    if not sealed_hash:
        return True, "no retriever_config_sha256 in seal; skip"
    if not config_path.exists():
        return False, "ADR-006: seal requires docs/retriever_config.yaml"
    live = hashlib.sha256(config_path.read_bytes()).hexdigest()
    if live != sealed_hash:
        return False, f"ADR-006 refuse: live={live} != sealed={sealed_hash}"
    return True, f"ADR-006 ok: retriever_config_sha256={live}"




def load_items(evalset: str) -> list[dict[str, Any]]:
    """Load items. For smoke we accept placeholder or public_dev."""
    candidates = [
        Path("evalset") / f"{evalset}.jsonl",
        Path("evalset") / "sample_item.json",
        Path("evalset") / "public_dev.jsonl",
    ]
    items: list[dict[str, Any]] = []
    for path in candidates:
        if not path.exists():
            continue
        if path.suffix == ".json":
            items.append(json.loads(path.read_text()))
            break
        with path.open() as f:
            for line in f:
                line = line.strip()
                if line:
                    items.append(json.loads(line))
        if items:
            break
    return items


def main() -> int:
    parser = argparse.ArgumentParser(description="Kouka harness runner (Week 1 smoke + matrix)")
    parser.add_argument("--evalset", default="placeholder")
    parser.add_argument("--models", default="m1", help="m1 | m2 | all (for full smoke matrix)")
    parser.add_argument("--condition", default="c1", choices=["c1", "c2", "all"])
    parser.add_argument("--mode", default="smoke", choices=["smoke", "baseline", "final"])
    parser.add_argument("--freeze-tag", default=None)
    parser.add_argument("--seal", default=None, help="Path to SEAL_MANIFEST.json (final mode)")
    parser.add_argument("--stub", action="store_true", help="Force stub adapter (default for placeholder)")
    parser.add_argument("--runs", type=int, default=1, help="Number of runs per item (smoke matrix uses 2)")
    args = parser.parse_args()

    if args.mode == "final" and not args.seal:
        print("[kouka] --mode=final requires --seal=SEAL_MANIFEST.json", file=sys.stderr)
        return 2

    # ADR-006: when a seal is provided, refuse if live retriever config hash ≠ sealed hash
    if args.seal:
        seal_path = Path(args.seal)
        if not seal_path.exists():
            print(f"[kouka] seal not found: {seal_path}", file=sys.stderr)
            return 2
        seal = json.loads(seal_path.read_text())
        ok, msg = verify_retriever_seal(seal)
        if not ok:
            print(f"[kouka] {msg}", file=sys.stderr)
            return 2
        if "ok" in msg:
            print(f"[kouka] {msg}")

    items = load_items(args.evalset)
    if not items:
        print(f"[kouka] no items found for evalset={args.evalset}", file=sys.stderr)
        return 1

    # Full smoke matrix (B1): 3 items × 2 adapters × 2 conditions × 2 runs
    is_full_matrix = (
        args.mode == "smoke"
        and args.models == "all"
        and args.condition == "all"
    )

    print(
        f"[kouka] runner mode={args.mode} evalset={args.evalset} "
        f"models={args.models} condition={args.condition} items={len(items)} "
        f"full_matrix={is_full_matrix}"
    )

    use_stub = args.stub or args.evalset == "placeholder" or args.mode == "smoke"

    # Output path: 1.12 specifies baselines/results/smoke/scores.json for the placeholder run
    if args.evalset == "placeholder" or args.mode == "smoke":
        out_dir = Path("baselines/results/smoke")
    else:
        out_dir = Path("baselines/results") / (args.models if args.models != "all" else "matrix")
    out_dir.mkdir(parents=True, exist_ok=True)

    rows = []

    if is_full_matrix:
        adapters = {
            "m1": OpenAIAdapter(model="gpt-4o-mini", stub=use_stub, mode="smoke"),
            "m2": AnthropicAdapter(model="claude-3-5-sonnet-20241022", stub=use_stub, mode="smoke"),
        }
        conditions = ["c1", "c2"]
        n_runs = 2
        for model_key, adapter in adapters.items():
            for condition in conditions:
                for run_idx in range(n_runs):
                    for item in items:
                        passages = []
                        if condition == "c2":
                            passages = [
                                "geo-facts#capitals: Paris is the capital of France. Berlin is the capital of Germany."
                            ]
                        resp = adapter.generate(item.get("question", ""), passages)
                        rows.append(
                            {
                                "item_id": item.get("id"),
                                "split": item.get("split"),
                                "condition": condition,
                                "model": model_key,
                                "adapter": "openai-stub" if model_key == "m1" else "anthropic-stub",
                                "run_index": run_idx,
                                "parse_status": resp.parse_status,
                                "placeholder": item.get("placeholder", False),
                                "answer_text": resp.text,
                                "raw_sha256": resp.raw_sha256,
                                "tokens_in": resp.tokens_in,
                                "tokens_out": resp.tokens_out,
                                "latency_ms": resp.latency_ms,
                                "cost_usd": resp.cost_usd,
                                "metrics": {
                                    "correctness": None,
                                    "citation_precision": None,
                                    "citation_recall": None,
                                    "faithfulness": None,
                                    "factscore": None,
                                    "abstention_tpr": None,
                                    "cost_usd": resp.cost_usd or 0.0,
                                    "latency_ms": resp.latency_ms or 0.0,
                                },
                            }
                        )
        adapter_label = "matrix-stub"
        models_label = "m1,m2"
        condition_label = "c1,c2"
    else:
        # Legacy single-path (1.12 acceptance)
        adapter = OpenAIAdapter(model="gpt-4o-mini", stub=use_stub)
        n_runs = max(1, args.runs)
        for run_idx in range(n_runs):
            for item in items:
                passages = []
                if args.condition == "c2":
                    passages = [
                        "geo-facts#capitals: Paris is the capital of France. Berlin is the capital of Germany."
                    ]
                resp = adapter.generate(item.get("question", ""), passages)
                rows.append(
                    {
                        "item_id": item.get("id"),
                        "split": item.get("split"),
                        "condition": args.condition,
                        "model": args.models,
                        "adapter": "openai-stub" if use_stub else "openai",
                        "run_index": run_idx,
                        "parse_status": resp.parse_status,
                        "placeholder": item.get("placeholder", False),
                        "answer_text": resp.text,
                        "raw_sha256": resp.raw_sha256,
                        "tokens_in": resp.tokens_in,
                        "tokens_out": resp.tokens_out,
                        "latency_ms": resp.latency_ms,
                        "cost_usd": resp.cost_usd,
                        "metrics": {
                            "correctness": None,
                            "citation_precision": None,
                            "citation_recall": None,
                            "faithfulness": None,
                            "factscore": None,
                            "abstention_tpr": None,
                            "cost_usd": resp.cost_usd or 0.0,
                            "latency_ms": resp.latency_ms or 0.0,
                        },
                    }
                )
        adapter_label = "openai-stub" if use_stub else "openai"
        models_label = args.models
        condition_label = args.condition

    scores = {
        "status": "smoke",
        "mode": args.mode,
        "evalset": args.evalset,
        "models": models_label,
        "condition": condition_label,
        "n_items": len(items),
        "n_rows": len(rows),
        "adapter": adapter_label,
        "full_matrix": is_full_matrix,
        "note": (
            "B1 full smoke matrix (3 items × 2 adapters × 2 conditions × 2 runs). Stub adapters. "
            if is_full_matrix
            else "Week 1 smoke path (1.12). Stub adapter used for offline acceptance. Real scoring in later weeks."
        ),
        "rows": rows,
    }
    out_path = out_dir / "scores.json"
    out_path.write_text(json.dumps(scores, indent=2))
    print(f"[kouka] wrote {out_path} (n_rows={len(rows)})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
