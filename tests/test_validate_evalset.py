"""Unit tests for scripts/validate_evalset.py rule checks (E5)."""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "validate_evalset.py"

spec = importlib.util.spec_from_file_location("validate_evalset", SCRIPT)
mod = importlib.util.module_from_spec(spec)
sys.modules["validate_evalset"] = mod
spec.loader.exec_module(mod)


def base_item(**overrides):
    item = {
        "id": "t1",
        "split": "public_dev",
        "question": "What is X?",
        "answerable": True,
        "difficulty": "easy",
        "gold_answer": "Y",
        "answer_variants": [],
        "required_citations": ["DOC-0001#s1"],
        "acceptable_citations": ["DOC-0001#s1", "DOC-0001#s2"],
        "author": "expert-a",
        "reviewer": "expert-b",
        "drafted_by": "human",
        "corpus_version": "v0",
    }
    item.update(overrides)
    return item


def test_valid_item_passes():
    codes = mod.check_rules(base_item(), anchors={"DOC-0001#s1", "DOC-0001#s2"})
    assert codes == []


def test_required_not_subset_fails():
    codes = mod.check_rules(
        base_item(required_citations=["DOC-0001#s9"], acceptable_citations=["DOC-0001#s1"]),
        anchors={"DOC-0001#s1", "DOC-0001#s9"},
    )
    assert "CITATION_SUBSET" in codes


def test_unresolvable_citation_fails():
    codes = mod.check_rules(base_item(), anchors={"DOC-0001#s2"})
    assert "UNRESOLVABLE_CITATION" in codes


def test_placeholder_leak_fails():
    codes = mod.check_rules(
        base_item(placeholder=True, split="public_dev", drafted_by="human"),
        anchors=None,
    )
    assert "PLACEHOLDER_LEAK_INTO_SPLIT" in codes


def test_missing_drafted_by_fails():
    item = base_item()
    del item["drafted_by"]
    codes = mod.check_rules(item, anchors=None)
    assert "MISSING_DRAFTED_BY" in codes


def test_unanswerable_with_required_fails():
    codes = mod.check_rules(
        base_item(answerable=False, gold_answer="", difficulty=None, required_citations=["DOC-0001#s1"]),
        anchors=None,
    )
    assert "UNANSWERABLE_HAS_REQUIRED" in codes
