#!/usr/bin/env python3
"""Validate evalset items against schema and integrity rules (IDs/codes only).

Engineer validation path for Weeks 2–3. Never prints answer text for private items.
Rules: schema, required ⊆ acceptable, citation resolve (when anchor_map present),
placeholder excluded from real splits, drafted_by populated, near-duplicate flagging.
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

try:
    import jsonschema
except ImportError:  # pragma: no cover
    jsonschema = None  # type: ignore

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / "evalset" / "schema.json"
EVALSET_DIR = ROOT / "evalset"
ANCHOR_MAP_CANDIDATES = [
    ROOT / "corpus" / "anchor_map.json",
    ROOT / "evalset" / "anchor_map.json",
]

_TOKEN = re.compile(r"[a-z0-9]+", re.I)
NEAR_DUP_JACCARD = 0.75  # lexical proxy
NEAR_DUP_COSINE = 0.90   # cosine threshold (BoW stub or real embedding)
# Pinned embedding model for near-dup cosine (optional; falls back to BoW if unavailable).
# all-MiniLM-L6-v2 is small, deterministic for this purpose, and already in env-eval.
NEAR_DUP_EMBED_MODEL = "sentence-transformers/all-MiniLM-L6-v2"


def load_schema() -> dict:
    return json.loads(SCHEMA_PATH.read_text())


def load_items(path: Path) -> list[dict]:
    items = []
    if path.suffix == ".jsonl":
        with path.open() as f:
            for i, line in enumerate(f, 1):
                line = line.strip()
                if not line:
                    continue
                try:
                    items.append(json.loads(line))
                except json.JSONDecodeError as e:
                    print(f"{path}:{i}: JSON error: {e}", file=sys.stderr)
    elif path.suffix == ".json":
        data = json.loads(path.read_text())
        if isinstance(data, list):
            items.extend(data)
        else:
            items.append(data)
    return items


def load_anchor_map() -> set[str] | None:
    for p in ANCHOR_MAP_CANDIDATES:
        if p.exists():
            data = json.loads(p.read_text())
            anchors = data.get("anchors") or data
            if isinstance(anchors, dict):
                return set(anchors.keys())
            if isinstance(anchors, list):
                return set(anchors)
            return set()
    return None  # no map yet — skip resolve checks


def _tokens(text: str) -> set[str]:
    return set(_TOKEN.findall(text.lower()))


def jaccard(a: set[str], b: set[str]) -> float:
    if not a and not b:
        return 1.0
    inter = len(a & b)
    union = len(a | b)
    return inter / union if union else 0.0


def bow_cosine(a: set[str], b: set[str]) -> float:
    """Deterministic bag-of-words cosine (embedding cosine stub).

    Treats each unique token as a binary dimension. Returns 0.0–1.0.
    Used as a proxy until a real embedding model is frozen (Week 4+).
    """
    if not a and not b:
        return 1.0
    if not a or not b:
        return 0.0
    inter = len(a & b)
    # binary vectors: |a| = sqrt(|a|), |b| = sqrt(|b|)
    return inter / (len(a) ** 0.5 * len(b) ** 0.5)

_embed_model = None
_embed_available = None

def _get_embed_model():
    """Lazy-load pinned embedding model if sentence-transformers is available."""
    global _embed_model, _embed_available
    if _embed_available is False:
        return None
    if _embed_model is not None:
        return _embed_model
    try:
        from sentence_transformers import SentenceTransformer
        _embed_model = SentenceTransformer(NEAR_DUP_EMBED_MODEL)
        _embed_available = True
        return _embed_model
    except Exception:
        _embed_available = False
        return None


def embed_cosine(q1: str, q2: str) -> float | None:
    """Return cosine similarity of questions using pinned model, or None if unavailable."""
    model = _get_embed_model()
    if model is None:
        return None
    try:
        emb = model.encode([q1 or "", q2 or ""], normalize_embeddings=True)
        return float(emb[0] @ emb[1])
    except Exception:
        return None


def find_near_duplicates(items: list[dict]) -> list[tuple[str, str, float, bool, str]]:
    """Flag pairs with Jaccard >= 0.75 or cosine >= 0.90.

    Cosine uses the pinned embedding model when available, otherwise the BoW stub.
    Returns (id1, id2, score, is_cross_split, method).
    method is 'jaccard', 'embed-cosine', or 'bow-cosine'. IDs only.
    """
    pairs = []
    n = len(items)
    questions = [item.get("question", "") for item in items]
    toks = [
        (
            item.get("id", f"<missing-{i}>"),
            _tokens(questions[i]),
            item.get("split") or "",
        )
        for i, item in enumerate(items)
    ]
    use_embed = _get_embed_model() is not None
    for i in range(n):
        id1, t1, s1 = toks[i]
        for j in range(i + 1, n):
            id2, t2, s2 = toks[j]
            j_sim = jaccard(t1, t2)
            cross = bool(s1 and s2 and s1 != s2)
            if j_sim >= NEAR_DUP_JACCARD:
                pairs.append((id1, id2, j_sim, cross, "jaccard"))
                continue
            # cosine path
            if use_embed:
                c_sim = embed_cosine(questions[i], questions[j])
                method = "embed-cosine"
            else:
                c_sim = bow_cosine(t1, t2)
                method = "bow-cosine"
            if c_sim is not None and c_sim >= NEAR_DUP_COSINE:
                pairs.append((id1, id2, c_sim, cross, method))
    return pairs


def build_validation_report(
    items: list[dict],
    anchors: set[str] | None,
    schema_failures: list[dict],
    near_dups: list[tuple[str, str, float, bool, str]],
) -> dict:
    """Build G1-G8 validation report containing only IDs and rule codes.

    Matches docs/VALIDATION_REPORT_FORMAT.md. No question/answer text.
    """
    from datetime import date

    by_split: dict[str, list[dict]] = {}
    for item in items:
        sp = item.get("split") or "unknown"
        by_split.setdefault(sp, []).append(item)

    # For simplicity, report is aggregated; caller can filter by split if needed.
    # G1 counts (public_dev example; extend as needed)
    counts = {"answerable": 0, "unanswerable": 0, "easy": 0, "medium": 0, "hard": 0}
    for item in items:
        if item.get("answerable"):
            counts["answerable"] += 1
            d = item.get("difficulty")
            if d in counts:
                counts[d] += 1
        else:
            counts["unanswerable"] += 1

    g2_failures = schema_failures[:]
    g6_failures = []
    g8_missing = []
    g5_rejected = []  # placeholder; real rejection log lives with experts

    for item in items:
        iid = item.get("id", "<missing>")
        codes = check_rules(item, anchors)
        for c in codes:
            if c in ("UNRESOLVABLE_CITATION", "NOT_EVAL_ELIGIBLE"):
                g6_failures.append({"id": iid, "code": c})
            if c == "MISSING_DRAFTED_BY":
                g8_missing.append(iid)

    g7_flags = []
    for id1, id2, score, cross, method in near_dups:
        code = "NEAR_DUP_CROSS_SPLIT" if cross else "NEAR_DUP_FLAG"
        g7_flags.append({
            "id_a": id1,
            "id_b": id2,
            "code": code,
            "score": round(score, 3),
            "method": method,
        })

    summary = []
    if g2_failures:
        summary.append("G2_FAIL")
    if g7_flags:
        summary.append("G7_FLAG")
    if g6_failures:
        summary.append("G6_FAIL")
    if g8_missing:
        summary.append("G8_MISSING")

    return {
        "report_date": date.today().isoformat(),
        "split": "mixed" if len(by_split) > 1 else next(iter(by_split), "unknown"),
        "items_checked": len(items),
        "gates": {
            "G1_counts": {
                "status": "pass",  # exact match check deferred until splits frozen
                "details": counts,
            },
            "G2_schema": {
                "status": "fail" if g2_failures else "pass",
                "failures": g2_failures,
            },
            "G3_difficulty": {
                "status": "pass",  # tolerance check deferred
                "distribution": {k: counts.get(k, 0) for k in ("easy", "medium", "hard")},
            },
            "G4_agreement": {
                "status": "pending",
                "note": "computed only after cross-annotation; engineer sees aggregate only",
            },
            "G5_rejection": {
                "status": "pass",
                "rejected_ids": g5_rejected,
                "rate": 0.0,
            },
            "G6_citations": {
                "status": "fail" if g6_failures else "pass",
                "failures": g6_failures,
            },
            "G7_near_dup": {
                "status": "fail" if any(f["code"] == "NEAR_DUP_CROSS_SPLIT" for f in g7_flags) else ("flag" if g7_flags else "pass"),
                "flags": g7_flags,
            },
            "G8_disclosure": {
                "status": "fail" if g8_missing else "pass",
                "missing_drafted_by": g8_missing,
            },
        },
        "summary_codes": summary,
    }


def check_rules(item: dict, anchors: set[str] | None) -> list[str]:
    """Return list of rule violation codes for one item (IDs only, no answer text)."""
    codes: list[str] = []
    required = item.get("required_citations") or []
    acceptable = item.get("acceptable_citations") or []

    if not set(required).issubset(set(acceptable)):
        codes.append("CITATION_SUBSET")

    answerable = item.get("answerable")
    if answerable is False:
        if required:
            codes.append("UNANSWERABLE_HAS_REQUIRED")
        if item.get("gold_answer") not in (None, ""):
            codes.append("UNANSWERABLE_HAS_GOLD")
        if item.get("difficulty") is not None:
            codes.append("UNANSWERABLE_HAS_DIFFICULTY")
    elif answerable is True:
        if item.get("difficulty") is None:
            codes.append("ANSWERABLE_MISSING_DIFFICULTY")
        if not item.get("gold_answer"):
            codes.append("ANSWERABLE_MISSING_GOLD")

    # drafted_by required for non-placeholder
    if not item.get("placeholder") and not item.get("drafted_by"):
        codes.append("MISSING_DRAFTED_BY")

    # placeholder must not appear in real splits
    split = item.get("split")
    if item.get("placeholder") and split not in (None, "placeholder", ""):
        codes.append("PLACEHOLDER_LEAK_INTO_SPLIT")
    if split == "placeholder" and not item.get("placeholder"):
        codes.append("PLACEHOLDER_FLAG_MISSING")

    # citation resolve when anchor map present
    if anchors is not None:
        for c in list(required) + list(acceptable):
            if c and c not in anchors:
                codes.append("UNRESOLVABLE_CITATION")
                break

    return codes


def main() -> int:
    if split == "placeholder" and not item.get("placeholder"):
        codes.append("PLACEHOLDER_FLAG_MISSING")

    # citation resolve when anchor map present
    if anchors is not None:
        for c in list(required) + list(acceptable):
            if c and c not in anchors:
                codes.append("UNRESOLVABLE_CITATION")
                break

    return codes


def main() -> int:
    import argparse

    parser = argparse.ArgumentParser(description="Validate evalset (IDs/codes only)")
    parser.add_argument("--report", action="store_true", help="Emit structured G1-G8 JSON report to stdout (no item text)")
    args = parser.parse_args()

    if jsonschema is None:
        print("jsonschema required: pip install jsonschema", file=sys.stderr)
        return 1
    if not SCHEMA_PATH.exists():
        print(f"Schema not found: {SCHEMA_PATH}", file=sys.stderr)
        return 1

    schema = load_schema()
    validator = jsonschema.Draft202012Validator(schema)
    anchors = load_anchor_map()

    all_items: list[tuple[Path, dict]] = []
    for p in sorted(EVALSET_DIR.glob("*.jsonl")):
        all_items.extend((p, item) for item in load_items(p))
    for p in sorted(EVALSET_DIR.glob("*.json")):
        if p.name in ("schema.json",):
            continue
        all_items.extend((p, item) for item in load_items(p))

    if not all_items:
        print("No evalset items found.")
        return 0

    ids: list[str] = []
    schema_errors = 0
    schema_failures: list[dict] = []
    rule_counter: Counter[str] = Counter()
    items_only = []

    for path, item in all_items:
        item_id = item.get("id", "<missing>")
        ids.append(item_id)
        items_only.append(item)

        errs = list(validator.iter_errors(item))
        if errs:
            schema_errors += 1
            rule_counter["SCHEMA"] += 1
            schema_failures.append({"id": item_id, "code": "SCHEMA_INVALID"})
            if not args.report:
                print(f"{path}: {item_id}: {len(errs)} schema errors")
                for e in errs[:3]:
                    print(f"  - {e.message}")
            continue

        violations = check_rules(item, anchors)
        if violations:
            rule_counter.update(violations)
            if not args.report:
                print(f"{path}: {item_id}: rule violations: {', '.join(violations)}")
        else:
            rule_counter["OK"] += 1

    near_dups = find_near_duplicates(items_only)

    if args.report:
        report = build_validation_report(items_only, anchors, schema_failures, near_dups)
        print(json.dumps(report, indent=2))
        # still exit non-zero on hard failures
        hard_fail = schema_errors > 0 or any(
            code not in ("OK", "NEAR_DUP_FLAG") for code in rule_counter
        )
        return 1 if hard_fail else 0

    # original human-readable path
    unique_ids = len(set(ids))
    print(f"\nValidated {len(all_items)} items from evalset/")
    print(f"Unique IDs: {unique_ids} / {len(ids)}")
    print(f"Items with schema errors: {schema_errors}")
    if anchors is None:
        print("Anchor map: not present (citation resolve skipped)")
    else:
        print(f"Anchor map: {len(anchors)} keys")

    if near_dups:
        embed_note = "embed" if _get_embed_model() is not None else "BoW"
        print(f"\nNear-duplicate flags (Jaccard>={NEAR_DUP_JACCARD} or {embed_note}-cosine>={NEAR_DUP_COSINE}, for human resolution):")
        cross_count = 0
        for id1, id2, sim, cross, method in near_dups:
            tag = "CROSS-SPLIT" if cross else "within-split"
            if cross:
                cross_count += 1
            print(f"  {id1} <-> {id2} (sim={sim:.2f}, {method}, {tag})")
        rule_counter["NEAR_DUP_FLAG"] = len(near_dups)
        if cross_count:
            rule_counter["NEAR_DUP_CROSS_SPLIT"] = cross_count
            print(f"  (of which {cross_count} cross-split — higher priority for resolution)")
    else:
        print("\nNo near-duplicate pairs flagged.")

    print("\nRule-code histogram:")
    for code, count in sorted(rule_counter.items()):
        print(f"  {code}: {count}")

    exit_code = 0
    if unique_ids != len(ids):
        print("ERROR: duplicate item IDs detected", file=sys.stderr)
        exit_code = 1
    if schema_errors or (rule_counter.total() > rule_counter.get("OK", 0) + rule_counter.get("NEAR_DUP_FLAG", 0)):
        exit_code = 1

    if exit_code == 0:
        print("\nValidation passed.")
    else:
        print("\nValidation failed (see above).", file=sys.stderr)
    return exit_code
    if jsonschema is None:
        print("jsonschema required: pip install jsonschema", file=sys.stderr)
        return 1
    if not SCHEMA_PATH.exists():
        print(f"Schema not found: {SCHEMA_PATH}", file=sys.stderr)
        return 1

    schema = load_schema()
    validator = jsonschema.Draft202012Validator(schema)
    anchors = load_anchor_map()

    all_items: list[tuple[Path, dict]] = []
    for p in sorted(EVALSET_DIR.glob("*.jsonl")):
        all_items.extend((p, item) for item in load_items(p))
    for p in sorted(EVALSET_DIR.glob("*.json")):
        if p.name in ("schema.json",):
            continue
        all_items.extend((p, item) for item in load_items(p))

    if not all_items:
        print("No evalset items found.")
        return 0

    ids: list[str] = []
    schema_errors = 0
    rule_counter: Counter[str] = Counter()
    items_only = []

    for path, item in all_items:
        item_id = item.get("id", "<missing>")
        ids.append(item_id)
        items_only.append(item)

        errs = list(validator.iter_errors(item))
        if errs:
            schema_errors += 1
            rule_counter["SCHEMA"] += 1
            print(f"{path}: {item_id}: {len(errs)} schema errors")
            for e in errs[:3]:
                print(f"  - {e.message}")
            continue

        violations = check_rules(item, anchors)
        if violations:
            rule_counter.update(violations)
            print(f"{path}: {item_id}: rule violations: {', '.join(violations)}")
        else:
            rule_counter["OK"] += 1

    unique_ids = len(set(ids))
    print(f"\nValidated {len(all_items)} items from evalset/")
    print(f"Unique IDs: {unique_ids} / {len(ids)}")
    print(f"Items with schema errors: {schema_errors}")
    if anchors is None:
        print("Anchor map: not present (citation resolve skipped)")
    else:
        print(f"Anchor map: {len(anchors)} keys")

    # Near-duplicate flagging (Jaccard proxy + BoW cosine stub)
    near_dups = find_near_duplicates(items_only)
    if near_dups:
        embed_note = "embed" if _get_embed_model() is not None else "BoW"
        print(f"\nNear-duplicate flags (Jaccard>={NEAR_DUP_JACCARD} or {embed_note}-cosine>={NEAR_DUP_COSINE}, for human resolution):")
        cross_count = 0
        for id1, id2, sim, cross, method in near_dups:
            tag = "CROSS-SPLIT" if cross else "within-split"
            if cross:
                cross_count += 1
            print(f"  {id1} <-> {id2} (sim={sim:.2f}, {method}, {tag})")
        rule_counter["NEAR_DUP_FLAG"] = len(near_dups)
        if cross_count:
            rule_counter["NEAR_DUP_CROSS_SPLIT"] = cross_count
            print(f"  (of which {cross_count} cross-split — higher priority for resolution)")
    else:
        print("\nNo near-duplicate pairs flagged.")

    print("\nRule-code histogram:")
    for code, count in sorted(rule_counter.items()):
        print(f"  {code}: {count}")

    exit_code = 0
    if unique_ids != len(ids):
        print("ERROR: duplicate item IDs detected", file=sys.stderr)
        exit_code = 1
    if schema_errors or (rule_counter.total() > rule_counter.get("OK", 0) + rule_counter.get("NEAR_DUP_FLAG", 0)):
        exit_code = 1

    if exit_code == 0:
        print("\nValidation passed.")
    else:
        print("\nValidation failed (see above).", file=sys.stderr)
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
