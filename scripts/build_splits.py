#!/usr/bin/env python3
"""Build frozen splits from gold items with fixed seed (Week 3 Fri engineer step).

Accepts a single JSONL of accepted items, stratifies into public_dev / calibration / private_gold
per Section 3.1 quotas, records seed, and emits split files + manifest.

Never embeds private text in public logs; IDs only in reports.
Usage:
  python scripts/build_splits.py --input accepted.jsonl --seed 42 --out-dir evalset/splits
"""
from __future__ import annotations

import argparse
import json
import random
from pathlib import Path
from typing import Dict, List


QUOTAS = {
    "public_dev": {"total": 120, "unanswerable": 20, "easy": 24, "medium": 60, "hard": 16},
    "calibration": {"total": 60, "unanswerable": 10, "easy": 12, "medium": 30, "hard": 8},
    "private_gold": {"total": 360, "unanswerable": 80, "easy": 56, "medium": 180, "hard": 44},
}


def load_items(path: Path) -> List[dict]:
    items = []
    with path.open() as f:
        for line in f:
            if line.strip():
                items.append(json.loads(line))
    return items


def stratify(items: List[dict], seed: int) -> Dict[str, List[dict]]:
    rng = random.Random(seed)
    # Placeholder: group by answerable/difficulty if present; real impl uses expert labels
    answerable = [i for i in items if not i.get("unanswerable")]
    unanswerable = [i for i in items if i.get("unanswerable")]
    rng.shuffle(answerable)
    rng.shuffle(unanswerable)
    # Simplified assignment for skeleton; full version enforces exact quotas + near-dup checks
    splits = {"public_dev": [], "calibration": [], "private_gold": []}
    # Assign unanswerable first
    for split, q in QUOTAS.items():
        n = q["unanswerable"]
        splits[split].extend(unanswerable[:n])
        unanswerable = unanswerable[n:]
    # Remaining to answerable pools (real: by tier)
    remaining = answerable + unanswerable
    rng.shuffle(remaining)
    idx = 0
    for split, q in QUOTAS.items():
        need = q["total"] - len(splits[split])
        splits[split].extend(remaining[idx:idx + need])
        idx += need
    return splits


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", type=Path, required=True)
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--out-dir", type=Path, default=Path("evalset/splits"))
    args = ap.parse_args()
    items = load_items(args.input)
    splits = stratify(items, args.seed)
    args.out_dir.mkdir(parents=True, exist_ok=True)
    manifest = {"seed": args.seed, "counts": {k: len(v) for k, v in splits.items()}}
    for name, batch in splits.items():
        out = args.out_dir / f"{name}.jsonl"
        with out.open("w") as f:
            for item in batch:
                f.write(json.dumps(item) + "\n")
        print(f"{name}: {len(batch)} items -> {out}")
    with (args.out_dir / "splits_manifest.json").open("w") as f:
        json.dump(manifest, f, indent=2)
    print(f"Manifest: seed={args.seed}")


if __name__ == "__main__":
    main()
