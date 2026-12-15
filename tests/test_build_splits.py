"""Unit tests for split builder (Week 3 prep, refined)."""
import json
from pathlib import Path
import tempfile
import pytest
from scripts.build_splits import stratify, QUOTAS, find_cross_split_near_dups


def test_quotas_match_handoff():
    assert QUOTAS["public_dev"] == {"total": 120, "unanswerable": 20, "answerable": 100}
    assert QUOTAS["calibration"] == {"total": 100, "unanswerable": 40, "answerable": 60}
    assert QUOTAS["private_gold"] == {"total": 360, "unanswerable": 60, "answerable": 300}


def test_stratify_assigns_available_and_records_shortfall():
    # Small input: only 30 unanswerable + 50 answerable
    items = []
    for i in range(50):
        items.append({"id": f"a{i}", "answerable": True, "difficulty": ["easy", "medium", "hard"][i % 3], "question": f"q{i}"})
    for i in range(30):
        items.append({"id": f"u{i}", "unanswerable": True, "question": f"uq{i}"})
    splits, meta = stratify(items, seed=42)
    total = sum(len(v) for v in splits.values())
    assert total == 80  # all used
    # Unanswerable should be distributed (20/40/60 needed, only 30 available)
    u_counts = {k: sum(1 for it in v if it.get("unanswerable")) for k, v in splits.items()}
    assert sum(u_counts.values()) == 30
    assert "shortfalls" in meta
    assert meta["shortfalls"]  # some shortfalls expected


def test_near_dup_cross_split_flagged():
    items = [
        {"id": "1", "question": "what is the capital of france", "answerable": True},
        {"id": "2", "question": "what is the capital of france", "answerable": True},  # exact near-dup
        {"id": "3", "question": "completely different topic about chemistry", "answerable": True},
    ]
    splits, _ = stratify(items, seed=1)
    # Force them into different splits for the test by manual check
    pairs = find_cross_split_near_dups({"public_dev": [items[0]], "calibration": [items[1]], "private_gold": [items[2]]})
    assert len(pairs) >= 1
    assert pairs[0][4] >= 0.75


def test_full_quota_when_sufficient():
    # Synthetic full set
    items = []
    for i in range(100 + 60 + 300):  # answerable
        items.append({"id": f"a{i}", "answerable": True, "difficulty": "medium", "question": f"unique question {i}"})
    for i in range(20 + 40 + 60):  # unanswerable
        items.append({"id": f"u{i}", "unanswerable": True, "question": f"unanswerable unique {i}"})
    splits, meta = stratify(items, seed=42)
    for name, q in QUOTAS.items():
        assert len(splits[name]) == q["total"]
        u = sum(1 for it in splits[name] if it.get("unanswerable"))
        assert u == q["unanswerable"]
    assert not meta["shortfalls"]
