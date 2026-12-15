#!/usr/bin/env python3
"""Compute inter-annotator agreement (Cohen's kappa) for gold-set cross-annotation.

Week 3 engineer step: after experts independently answer 25 items each of the other's.
Input: two JSONL files with item_id and answer (or label). Outputs kappa and confusion.
Never prints item text; only IDs and metrics.

Usage:
  python scripts/compute_agreement.py --a expert_a.jsonl --b expert_b.jsonl --label-field answer
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path
from typing import Dict, Tuple

try:
    from sklearn.metrics import cohen_kappa_score
except ImportError:
    cohen_kappa_score = None  # type: ignore


def load_labels(path: Path, label_field: str) -> Dict[str, str]:
    labels = {}
    with path.open() as f:
        for line in f:
            if not line.strip():
                continue
            item = json.loads(line)
            iid = item.get("id") or item.get("item_id")
            label = item.get(label_field)
            if iid and label is not None:
                labels[str(iid)] = str(label).strip().lower()
    return labels


def compute_kappa(labels_a: Dict[str, str], labels_b: Dict[str, str]) -> Tuple[float, dict]:
    common = sorted(set(labels_a) & set(labels_b))
    if not common:
        return 0.0, {"n": 0, "error": "no overlapping IDs"}
    ya = [labels_a[i] for i in common]
    yb = [labels_b[i] for i in common]
    n = len(common)
    cats = sorted(set(ya) | set(yb))
    if cohen_kappa_score is None:
        p_o = sum(1 for a, b in zip(ya, yb) if a == b) / n
        cnt_a = Counter(ya)
        cnt_b = Counter(yb)
        p_e = sum((cnt_a[c] / n) * (cnt_b[c] / n) for c in cats)
        kappa = (p_o - p_e) / (1 - p_e) if p_e < 1 else 1.0
    else:
        kappa = float(cohen_kappa_score(ya, yb))
    confusion = {f"{a}->{b}": c for (a, b), c in Counter(zip(ya, yb)).items()}
    return kappa, {"n": n, "confusion": confusion, "categories": cats}


def main() -> int:
    p = argparse.ArgumentParser(description="Compute Cohen's kappa on overlapping item IDs")
    p.add_argument("--a", type=Path, required=True, help="Expert A labels JSONL")
    p.add_argument("--b", type=Path, required=True, help="Expert B labels JSONL")
    p.add_argument("--label-field", default="answer", help="Field containing the label/answer")
    p.add_argument("--out", type=Path, default=None, help="Write JSON report")
    args = p.parse_args()

    la = load_labels(args.a, args.label_field)
    lb = load_labels(args.b, args.label_field)
    kappa, details = compute_kappa(la, lb)

    report = {
        "kappa": round(kappa, 4),
        "n_overlapping": details["n"],
        "details": details,
        "note": "IDs only; no item text emitted. Threshold for acceptable agreement typically >0.6.",
    }
    print(json.dumps(report, indent=2))
    if args.out:
        args.out.write_text(json.dumps(report, indent=2))
        print(f"Wrote {args.out}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
