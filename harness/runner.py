"""Minimal harness runner - Week 1 smoke-test path + full matrix.

Acceptance (Week 1 / 1.12):
  python -m harness.runner --evalset=placeholder --models=m1 --condition=c2
  writes baselines/results/smoke/scores.json

B1 (while founder gate open): --mode=smoke --models=all produces
  3 items x 2 adapters x 2 conditions x 2 runs = 24-row scores.json
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Callable

from harness.adapters.anthropic_adapter import AnthropicAdapter
from harness.adapters.openai_adapter import OpenAIAdapter



# Public retrieval for C2 (Handoff 2.1 / 2.3)
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "reliability-core"))
try:
    from retrieval import HybridRetriever  # type: ignore
    PUBLIC_FIXTURES = [
        {"id": "geo-facts#capitals", "text": "Paris is the capital of France. Berlin is the capital of Germany."},
        {"id": "geo-facts#rivers", "text": "The Seine runs through Paris. The Spree runs through Berlin."},
        {"id": "unrelated#weather", "text": "It was rainy in London yesterday."},
        {"id": "geo-facts#europe", "text": "France is in Europe. Germany is in Europe."},
        {"id": "law#bank", "text": "A national bank is chartered by the federal government."},
    ]
    _PUBLIC_RETRIEVER = HybridRetriever(PUBLIC_FIXTURES, top_k=8)
except Exception:  # pragma: no cover
    _PUBLIC_RETRIEVER = None

def interleaved_order(configs: list[str], items: list[str], runs: int, seed: int = 42) -> list[tuple[str, str, int]]:
    """Pure deterministic interleaved order for sealed runs (Handoff 2.6 / 8.2).

    Returns list of (config, item_id, run_idx) in interleaved order.
    Full implementation used only in --mode=final.
    """
    import random
    rng = random.Random(seed)
    pairs = [(c, i, r) for c in configs for i in items for r in range(runs)]
    rng.shuffle(pairs)
    return pairs


def checkpoint_path(out_dir: Path, config: str) -> Path:
    """Skeleton checkpoint location (Handoff 2.6). Real resume in Week 8."""
    return out_dir / f"checkpoint_{config}.jsonl"

def verify_retriever_seal(
    seal: dict[str, Any], config_path: Path = Path("docs/retriever_config.yaml")
) -> tuple[bool, str]:
    """ADR-006: return (ok, message). Pure - unit-testable without subprocess."""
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


def build_result_row(
    item: dict[str, Any],
    resp: Any,
    condition: str,
    model: str,
    adapter_label: str,
    run_idx: int,
) -> dict[str, Any]:
    """Pure row builder for smoke/baseline results. Testable without I/O."""
    return {
        "item_id": item.get("id"),
        "split": item.get("split"),
        "condition": condition,
        "model": model,
        "adapter": adapter_label,
        "run_index": run_idx,
        "parse_status": getattr(resp, "parse_status", None),
        "placeholder": item.get("placeholder", False),
        "answer_text": getattr(resp, "text", None),
        "raw_sha256": getattr(resp, "raw_sha256", None),
        "tokens_in": getattr(resp, "tokens_in", None),
        "tokens_out": getattr(resp, "tokens_out", None),
        "latency_ms": getattr(resp, "latency_ms", None),
        "cost_usd": getattr(resp, "cost_usd", None),
        "metrics": {
            "correctness": None,
            "citation_precision": None,
            "citation_recall": None,
            "faithfulness": None,
            "factscore": None,
            "abstention_tpr": None,
            "cost_usd": getattr(resp, "cost_usd", None) or 0.0,
            "latency_ms": getattr(resp, "latency_ms", None) or 0.0,
        },
    }


def is_full_smoke_matrix(mode: str, models: str, condition: str) -> bool:
    """Pure: True when B1 full 24-row smoke matrix is requested."""
    return mode == "smoke" and models == "all" and condition == "all"


def output_dir_for(evalset: str, mode: str, models: str) -> Path:
    """Pure: decide baselines output directory (1.12 + matrix)."""
    if evalset == "placeholder" or mode == "smoke":
        return Path("baselines/results/smoke")
    return Path("baselines/results") / (models if models != "all" else "matrix")


def build_scores_payload(
    mode: str,
    evalset: str,
    models_label: str,
    condition_label: str,
    n_items: int,
    rows: list[dict[str, Any]],
    adapter_label: str,
    is_full_matrix: bool,
) -> dict[str, Any]:
    """Pure: construct the scores.json payload."""
    return {
        "status": "smoke",
        "mode": mode,
        "evalset": evalset,
        "models": models_label,
        "condition": condition_label,
        "n_items": n_items,
        "n_rows": len(rows),
        "adapter": adapter_label,
        "full_matrix": is_full_matrix,
        "note": (
            "B1 full smoke matrix (3 items x 2 adapters x 2 conditions x 2 runs). Stub adapters. "
            if is_full_matrix
            else "Week 1 smoke path (1.12). Stub adapter used for offline acceptance. Real scoring in later weeks."
        ),
        "rows": rows,
    }


def run_matrix(
    items: list[dict[str, Any]],
    *,
    is_full_matrix: bool,
    condition: str,
    models: str,
    use_stub: bool,
    n_runs: int,
    generate_fn: Callable[[Any, str, list[str]], Any] | None = None,
) -> tuple[list[dict[str, Any]], str, str, str]:
    """Expand items x models x conditions x runs and dispatch generate.

    Returns (rows, adapter_label, models_label, condition_label).
    Optional generate_fn enables in-process tests without real adapters.
    """
    rows: list[dict[str, Any]] = []

    def _gen(adapter: Any, question: str, passages: list[str]) -> Any:
        if generate_fn is not None:
            return generate_fn(adapter, question, passages)
        return adapter.generate(question, passages)

    if is_full_matrix:
        adapters = {
            "m1": OpenAIAdapter(model="gpt-4o-mini", stub=use_stub, mode="smoke"),
            "m2": AnthropicAdapter(model="claude-3-5-sonnet-20241022", stub=use_stub, mode="smoke"),
        }
        conditions = ["c1", "c2"]
        matrix_runs = 2
        for model_key, adapter in adapters.items():
            for cond in conditions:
                for run_idx in range(matrix_runs):
                    for item in items:
                        passages: list[str] = []
                        if cond == "c2" and _PUBLIC_RETRIEVER is not None:
                            hits = _PUBLIC_RETRIEVER.retrieve(item.get("question", ""))
                            passages = [f"{h['id']}: {h['text']}" for h in hits[:3]]
                        resp = _gen(adapter, item.get("question", ""), passages)
                        adapter_label = "openai-stub" if model_key == "m1" else "anthropic-stub"
                        rows.append(
                            build_result_row(
                                item, resp, cond, model_key, adapter_label, run_idx
                            )
                        )
        return rows, "matrix-stub", "m1,m2", "c1,c2"

    adapter = OpenAIAdapter(model="gpt-4o-mini", stub=use_stub)
    runs = max(1, n_runs)
    for run_idx in range(runs):
        for item in items:
            passages = []
            if condition == "c2" and _PUBLIC_RETRIEVER is not None:
                hits = _PUBLIC_RETRIEVER.retrieve(item.get("question", ""))
                passages = [f"{h['id']}: {h['text']}" for h in hits[:3]]
            resp = _gen(adapter, item.get("question", ""), passages)
            adapter_label = "openai-stub" if use_stub else "openai"
            rows.append(
                build_result_row(item, resp, condition, models, adapter_label, run_idx)
            )
    adapter_label = "openai-stub" if use_stub else "openai"
    return rows, adapter_label, models, condition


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

    if args.seal:
        seal_path = Path(args.seal)
        if not seal_path.exists():
            print(f"[kouka] seal not found: {seal_path}", file=sys.stderr)
            return 2
        seal = json.loads(seal_path.read_text())
        # Full file-manifest verification (Handoff 2.8)
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
        try:
            from verify_seal import verify_manifest  # type: ignore
            ok_full, msgs = verify_manifest(seal)
            for m in msgs:
                print(f"[kouka] seal {m}")
            if not ok_full:
                print("[kouka] REFUSE: full seal verification failed", file=sys.stderr)
                return 2
            print("[kouka] full seal OK")
        except ImportError as e:
            print(f"[kouka] verify_seal import failed: {e}", file=sys.stderr)
            return 2
        # Keep ADR-006 retriever check as additional
        ok, msg = verify_retriever_seal(seal)
        if not ok:
            print(f"[kouka] {msg}", file=sys.stderr)
            return 2
        if "ok" in msg:
            print(f"[kouka] {msg}")

    # Handoff 2.8: refuse to load private_gold / private paths unless --mode=final with verified seal
    if "private" in args.evalset.lower() or args.evalset == "private_gold":
        if args.mode != "final" or not args.seal:
            print("[kouka] REFUSE: private_gold / private paths require --mode=final with verified seal", file=sys.stderr)
            return 2

    items = load_items(args.evalset)
    if not items:
        print(f"[kouka] no items found for evalset={args.evalset}", file=sys.stderr)
        return 1

    is_full_matrix = is_full_smoke_matrix(args.mode, args.models, args.condition)

    print(
        f"[kouka] runner mode={args.mode} evalset={args.evalset} "
        f"models={args.models} condition={args.condition} items={len(items)} "
        f"full_matrix={is_full_matrix}"
    )

    use_stub = args.stub or args.evalset == "placeholder" or args.mode == "smoke"
    out_dir = output_dir_for(args.evalset, args.mode, args.models)
    out_dir.mkdir(parents=True, exist_ok=True)

    rows, adapter_label, models_label, condition_label = run_matrix(
        items,
        is_full_matrix=is_full_matrix,
        condition=args.condition,
        models=args.models,
        use_stub=use_stub,
        n_runs=args.runs,
    )

    scores = build_scores_payload(
        args.mode,
        args.evalset,
        models_label,
        condition_label,
        len(items),
        rows,
        adapter_label,
        is_full_matrix,
    )
    out_path = out_dir / "scores.json"
    out_path.write_text(json.dumps(scores, indent=2))
    print(f"[kouka] wrote {out_path} (n_rows={len(rows)})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
