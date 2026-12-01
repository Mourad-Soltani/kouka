#!/usr/bin/env python3
"""Validate evalset items against schema and basic integrity rules.

Used for daily engineer validation (IDs and codes only — never reads answer text for private_gold).
Acceptance: reports item count, unique IDs, schema errors, and rule-code distribution (histogram).
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

try:
    import jsonschema
except ImportError:
    print("jsonschema required: pip install jsonschema", file=sys.stderr)
    sys.exit(1)

SCHEMA_PATH = Path("evalset/schema.json")
EVALSET_DIR = Path("evalset")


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
        items.append(json.loads(path.read_text()))
    return items


def check_rules(item: dict) -> list[str]:
    """Return list of rule violation codes for this item. Empty list means OK."""
    codes = []
    required = item.get("required_citations", [])
    acceptable = item.get("acceptable_citations", [])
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

    if item.get("split") == "placeholder" and not item.get("placeholder"):
        codes.append("PLACEHOLDER_FLAG_MISSING")

    return codes


def main() -> int:
    if not SCHEMA_PATH.exists():
        print(f"Schema not found: {SCHEMA_PATH}", file=sys.stderr)
        return 1

    schema = load_schema()
    validator = jsonschema.Draft202012Validator(schema)

    all_items = []
    for p in EVALSET_DIR.glob("*.jsonl"):
        all_items.extend((p, item) for item in load_items(p))
    for p in EVALSET_DIR.glob("*.json"):
        if p.name == "schema.json":
            continue
        all_items.extend((p, item) for item in load_items(p))

    if not all_items:
        print("No evalset items found.")
        return 0

    ids = []
    schema_errors = 0
    rule_counter = Counter()
    item_rule_codes = []  # for reporting per-item if needed

    for path, item in all_items:
        item_id = item.get("id", "<missing>")
        ids.append(item_id)

        # Schema
        errs = list(validator.iter_errors(item))
        if errs:
            schema_errors += 1
            rule_counter["SCHEMA"] += 1
            print(f"{path}: {item_id}: {len(errs)} schema errors")
            for e in errs[:3]:
                print(f"  - {e.message}")
            item_rule_codes.append((item_id, ["SCHEMA"]))
            continue  # skip further rules if schema fails

        # Additional rules
        violations = check_rules(item)
        if violations:
            rule_counter.update(violations)
            print(f"{path}: {item_id}: rule violations: {', '.join(violations)}")
            item_rule_codes.append((item_id, violations))
        else:
            rule_counter["OK"] += 1
            item_rule_codes.append((item_id, ["OK"]))

    unique_ids = len(set(ids))
    print(f"\nValidated {len(all_items)} items from evalset/")
    print(f"Unique IDs: {unique_ids} / {len(ids)}")
    print(f"Items with schema errors: {schema_errors}")

    print("\nRule-code histogram:")
    for code, count in sorted(rule_counter.items()):
        print(f"  {code}: {count}")

    exit_code = 0
    if unique_ids != len(ids):
        print("ERROR: duplicate item IDs detected", file=sys.stderr)
        exit_code = 1
    if schema_errors or any(c != "OK" for c in rule_counter):
        # non-zero if any violations
        if schema_errors or rule_counter.total() > rule_counter.get("OK", 0):
            exit_code = 1

    if exit_code == 0:
        print("\nValidation passed.")
    else:
        print("\nValidation failed (see above).", file=sys.stderr)
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
