"""Minimal harness runner — Week 1 smoke-test path.

Acceptance (Week 1 / 1.12):
  python -m harness.runner --evalset=placeholder --models=m1 --condition=c2
  writes baselines/results/smoke/scores.json

Extended to the full matrix in later weeks.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

from harness.adapters.openai_adapter import OpenAIAdapter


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
    parser = argparse.ArgumentParser(description="Kouka harness runner (Week 1 smoke)")
    parser.add_argument("--evalset", default="placeholder")
    parser.add_argument("--models", default="m1")
    parser.add_argument("--condition", default="c1", choices=["c1", "c2"])
    parser.add_argument("--mode", default="smoke", choices=["smoke", "baseline", "final"])
    parser.add_argument("--freeze-tag", default=None)
    parser.add_argument("--seal", default=None, help="Path to SEAL_MANIFEST.json (final mode)")
    parser.add_argument("--stub", action="store_true", help="Force stub adapter (default for placeholder)")
    args = parser.parse_args()

    if args.mode == "final" and not args.seal:
        print("[kouka] --mode=final requires --seal=SEAL_MANIFEST.json", file=sys.stderr)
        return 2

    items = load_items(args.evalset)
    if not items:
        print(f"[kouka] no items found for evalset={args.evalset}", file=sys.stderr)
        return 1

    print(
        f"[kouka] runner mode={args.mode} evalset={args.evalset} "
        f"models={args.models} condition={args.condition} items={len(items)}"
    )

    # Adapter: stub for smoke / placeholder so 1.12 acceptance can be demonstrated offline
    use_stub = args.stub or args.evalset == "placeholder" or args.mode == "smoke"
    adapter = OpenAIAdapter(model="gpt-4o-mini", stub=use_stub)

    # Output path: 1.12 specifies baselines/results/smoke/scores.json for the placeholder run
    if args.evalset == "placeholder" or args.mode == "smoke":
        out_dir = Path("baselines/results/smoke")
    else:
        out_dir = Path("baselines/results") / args.models
    out_dir.mkdir(parents=True, exist_ok=True)

    rows = []
    for item in items:
        passages = []  # stub corpus for Week 1
        if args.condition == "c2":
            passages = ["geo-facts#capitals: Paris is the capital of France. Berlin is the capital of Germany."]
        resp = adapter.generate(item.get("question", ""), passages)
        rows.append(
            {
                "item_id": item.get("id"),
                "split": item.get("split"),
                "condition": args.condition,
                "model": args.models,
                "run_index": 0,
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

    scores = {
        "status": "smoke",
        "mode": args.mode,
        "evalset": args.evalset,
        "models": args.models,
        "condition": args.condition,
        "n_items": len(items),
        "n_rows": len(rows),
        "adapter": "openai-stub" if use_stub else "openai",
        "note": "Week 1 smoke path (1.12). Stub adapter used for offline acceptance. Real scoring in later weeks.",
        "rows": rows,
    }
    out_path = out_dir / "scores.json"
    out_path.write_text(json.dumps(scores, indent=2))
    print(f"[kouka] wrote {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
