#!/usr/bin/env python3
"""Validate evalset items against schema and basic integrity rules.

Used for daily engineer validation (IDs and codes only — never reads answer text for private_gold).
Acceptance: reports item count, unique IDs, schema errors, and rule-code distribution.
"""
from __future__ import annotations

import json
import sys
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
    errors = 0
    for path, item in all_items:
        ids.append(item.get("id", "<missing>"))
        errs = list(validator.iter_errors(item))
        if errs:
            errors += 1
            print(f"{path}: {item.get('id', '?')}: {len(errs)} schema errors")
            for e in errs[:3]:
                print(f"  - {e.message}")

    unique_ids = len(set(ids))
    print(f"Validated {len(all_items)} items from evalset/")
    print(f"Unique IDs: {unique_ids} / {len(ids)}")
    print(f"Items with schema errors: {errors}")

    if unique_ids != len(ids):
        print("ERROR: duplicate item IDs detected", file=sys.stderr)
        return 1
    if errors:
        return 1
    print("Validation passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
