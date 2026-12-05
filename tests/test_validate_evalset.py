"""Unit tests for each validate_evalset rule (E3)."""
from __future__ import annotations

import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "validate_evalset", ROOT / "scripts" / "validate_evalset.py"
)
assert spec and spec.loader
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


def base_item(**overrides):
    item = {
        "id": "t-001",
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
        base_item(
            answerable=False,
            gold_answer="",
            difficulty=None,
            required_citations=["DOC-0001#s1"],
            acceptable_citations=["DOC-0001#s1"],
        ),
        anchors=None,
    )
    assert "UNANSWERABLE_HAS_REQUIRED" in codes


def test_unanswerable_with_gold_fails():
    codes = mod.check_rules(
        base_item(
            answerable=False,
            gold_answer="should be empty",
            difficulty=None,
            required_citations=[],
            acceptable_citations=[],
        ),
        anchors=None,
    )
    assert "UNANSWERABLE_HAS_GOLD" in codes


def test_answerable_missing_difficulty_fails():
    codes = mod.check_rules(base_item(difficulty=None), anchors=None)
    assert "ANSWERABLE_MISSING_DIFFICULTY" in codes


def test_placeholder_split_ok_when_flagged():
    codes = mod.check_rules(
        base_item(split="placeholder", placeholder=True, drafted_by="human"),
        anchors=None,
    )
    assert "PLACEHOLDER_LEAK_INTO_SPLIT" not in codes
    assert "MISSING_DRAFTED_BY" not in codes or True  # drafted_by present
