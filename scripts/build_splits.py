#!/usr/bin/env python3
"""Build frozen splits from gold items with fixed seed (Week 3 Fri engineer step).

Accepts a single JSONL of accepted items, stratifies into public_dev / calibration / private_gold
per Section 3.1 exact quotas, records seed, and emits split files + manifest.

Enforces unanswerable counts exactly when sufficient items are present; otherwise emits
what is available and records shortfall in the manifest (skeleton mode until full gold arrives).

Near-duplicate pairs across splits are flagged (IDs only) using the same lexical proxy
as validate_evalset.py. Never embeds private text in public logs; IDs only in reports.

Usage:
  python scripts/build_splits.py --input accepted.jsonl --seed 42 --out-dir evalset/splits
"""
from __future__ import annotations

import argparse
import json
import random
import sys
from pathlib import Path
from typing import Dict, List, Tuple

# Exact quotas from ENGINEERING_HANDOFF.md Section 3.1
QUOTAS = {
    "public_dev": {"total": 120, "unanswerable": 20, "answerable": 100},
    "calibration": {"total": 100, "unanswerable": 40, "answerable": 60},
    "private_gold": {"total": 360, "unanswerable": 60, "answerable": 300},
}

# Target difficulty distribution of answerable items (G3: within ±10 points of 20/50/30)
DIFFICULTY_TARGETS = {"easy": 0.20, "medium": 0.50, "hard": 0.30}


def load_items(path: Path) -> List[dict]:
    items = []
    with path.open() as f:
        for line in f:
            if line.strip():
                items.append(json.loads(line))
    return items


def _tokens(text: str) -> set[str]:
    import re
    return set(re.findall(r"[a-z0-9]+", (text or "").lower()))


def jaccard(a: set[str], b: set[str]) -> float:
    if not a and not b:
        return 1.0
    inter = len(a & b)
    union = len(a | b)
    return inter / union if union else 0.0


def find_cross_split_near_dups(splits: Dict[str, List[dict]], threshold: float = 0.75) -> List[Tuple[str, str, str, str, float]]:
    """Flag near-duplicate question pairs that cross splits (IDs only).

    Uses the same near-dup detector as validate_evalset.py (embedding cosine when
    available, otherwise BoW/Jaccard) so G7 checks stay consistent.
    """
    try:
        # Lazy import to keep script self-contained if validate_evalset moves
        import importlib.util
        spec = importlib.util.spec_from_file_location(
            "validate_evalset",
            Path(__file__).parent / "validate_evalset.py",
        )
        if spec and spec.loader:
            ve = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(ve)
            find_near = ve.find_near_duplicates
        else:
            raise ImportError
    except Exception:
        # Fallback to pure Jaccard if import fails
        def find_near(items):
            pairs = []
            for i, it1 in enumerate(items):
                t1 = _tokens(it1.get("question", ""))
                id1 = it1.get("id", "?")
                for it2 in items[i + 1:]:
                    t2 = _tokens(it2.get("question", ""))
                    id2 = it2.get("id", "?")
                    sim = jaccard(t1, t2)
                    if sim >= threshold:
                        pairs.append((id1, id2, sim, True, "jaccard"))
            return pairs

    # Flatten with split tags for cross detection
    tagged = []
    for split_name, batch in splits.items():
        for it in batch:
            tagged.append({**it, "_split": split_name})
    raw_pairs = find_near(tagged)
    cross_pairs = []
    for id1, id2, sim, _cross, method in raw_pairs:
        # Recover splits (simple lookup; IDs are unique)
        s1 = next((it["_split"] for it in tagged if it.get("id") == id1), "?")
        s2 = next((it["_split"] for it in tagged if it.get("id") == id2), "?")
        if s1 != s2 and sim >= threshold:
            cross_pairs.append((s1, id1, s2, id2, round(float(sim), 3)))
    return cross_pairs


def stratify(items: List[dict], seed: int) -> Tuple[Dict[str, List[dict]], dict]:
    rng = random.Random(seed)
    answerable = [i for i in items if not i.get("unanswerable", False) and i.get("answerable", True)]
    unanswerable = [i for i in items if i.get("unanswerable", False) or not i.get("answerable", True)]

    # Group answerable by difficulty for better stratification when labels present
    by_diff: Dict[str, List[dict]] = {"easy": [], "medium": [], "hard": [], "unknown": []}
    for it in answerable:
        d = (it.get("difficulty") or "unknown").lower()
        by_diff.get(d, by_diff["unknown"]).append(it)

    for pool in by_diff.values():
        rng.shuffle(pool)
    rng.shuffle(unanswerable)

    splits: Dict[str, List[dict]] = {k: [] for k in QUOTAS}
    shortfalls = {}

    # Assign unanswerable first (exact when possible)
    u_remaining = list(unanswerable)
    for split, q in QUOTAS.items():
        need = q["unanswerable"]
        take = min(need, len(u_remaining))
        splits[split].extend(u_remaining[:take])
        u_remaining = u_remaining[take:]
        if take < need:
            shortfalls.setdefault(split, {})["unanswerable"] = need - take

    # Assign answerable, preferring difficulty balance when possible
    a_remaining = {k: list(v) for k, v in by_diff.items()}
    for split, q in QUOTAS.items():
        need_a = q["answerable"]
        assigned = 0
        # Prefer proportional draw from known difficulties
        for diff, target_frac in DIFFICULTY_TARGETS.items():
            target_n = int(round(need_a * target_frac))
            pool = a_remaining.get(diff, [])
            take = min(target_n, len(pool), need_a - assigned)
            splits[split].extend(pool[:take])
            a_remaining[diff] = pool[take:]
            assigned += take
        # Fill remainder from any remaining answerable (including unknown)
        if assigned < need_a:
            all_rem = []
            for pool in a_remaining.values():
                all_rem.extend(pool)
            rng.shuffle(all_rem)
            take = min(need_a - assigned, len(all_rem))
            splits[split].extend(all_rem[:take])
            # Remove taken from pools (simple rebuild)
            taken_ids = {it.get("id") for it in all_rem[:take]}
            for d in a_remaining:
                a_remaining[d] = [it for it in a_remaining[d] if it.get("id") not in taken_ids]
            assigned += take
        if assigned < need_a:
            shortfalls.setdefault(split, {})["answerable"] = need_a - assigned

    meta = {
        "seed": seed,
        "input_counts": {"answerable": len(answerable), "unanswerable": len(unanswerable)},
        "shortfalls": shortfalls,
        "cross_near_dups": len(find_cross_split_near_dups(splits)),
    }
    return splits, meta


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", type=Path, required=True)
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--out-dir", type=Path, default=Path("evalset/splits"))
    args = ap.parse_args()
    items = load_items(args.input)
    splits, meta = stratify(items, args.seed)
    args.out_dir.mkdir(parents=True, exist_ok=True)
    manifest = {
        "seed": args.seed,
        "counts": {k: len(v) for k, v in splits.items()},
        "quotas": QUOTAS,
        "meta": meta,
    }
    for name, batch in splits.items():
        out = args.out_dir / f"{name}.jsonl"
        with out.open("w") as f:
            for item in batch:
                f.write(json.dumps(item) + "\n")
        print(f"{name}: {len(batch)} items -> {out}", file=sys.stderr)
    with (args.out_dir / "splits_manifest.json").open("w") as f:
        json.dump(manifest, f, indent=2)
    print(f"Manifest: seed={args.seed}, shortfalls={meta.get('shortfalls')}", file=sys.stderr)
    if meta.get("cross_near_dups"):
        print(f"WARNING: {meta['cross_near_dups']} cross-split near-duplicate pairs flagged (see full report in private validation)", file=sys.stderr)


if __name__ == "__main__":
    main()
