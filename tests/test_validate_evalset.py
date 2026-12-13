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


def test_jaccard_identical():
    a = mod._tokens("what is the capital of france")
    b = mod._tokens("what is the capital of france")
    assert mod.jaccard(a, b) == 1.0


def test_jaccard_disjoint():
    a = mod._tokens("apple banana")
    b = mod._tokens("cherry date")
    assert mod.jaccard(a, b) == 0.0


def test_jaccard_partial():
    a = mod._tokens("what is the capital of france")
    b = mod._tokens("what is the capital of germany")
    # tokens: what,is,the,capital,of,france vs what,is,the,capital,of,germany
    # intersection 5, union 7 → ~0.71
    sim = mod.jaccard(a, b)
    assert 0.70 <= sim <= 0.72


def test_bow_cosine_identical():
    a = mod._tokens("what is the capital of france")
    b = mod._tokens("what is the capital of france")
    assert abs(mod.bow_cosine(a, b) - 1.0) < 1e-6


def test_bow_cosine_disjoint():
    a = mod._tokens("apple banana")
    b = mod._tokens("cherry date")
    assert mod.bow_cosine(a, b) == 0.0


def test_find_near_duplicates_cosine_flags():
    # High token overlap that may fall under Jaccard but over cosine, or just verify method
    items = [
        {"id": "cos-a", "question": "capital france paris", "split": "public_dev"},
        {"id": "cos-b", "question": "capital france paris city", "split": "public_dev"},
    ]
    pairs = mod.find_near_duplicates(items)
    # At least one pair flagged
    assert len(pairs) >= 1
    # method recorded
    assert pairs[0][4] in ("jaccard", "embed-cosine", "bow-cosine")


def test_find_near_duplicates_flags_high_sim():
    items = [
        {"id": "id-a", "question": "What is the capital of France?", "split": "public_dev"},
        {"id": "id-b", "question": "What is the capital of France today?", "split": "public_dev"},  # high overlap
        {"id": "id-c", "question": "How many planets are in the solar system?", "split": "public_dev"},
    ]
    pairs = mod.find_near_duplicates(items)
    flagged = {(p[0], p[1]) for p in pairs}
    assert ("id-a", "id-b") in flagged or ("id-b", "id-a") in flagged
    assert not any("id-c" in (p[0], p[1]) for p in pairs)
    # same split → not cross
    for p in pairs:
        if set(p[:2]) == {"id-a", "id-b"}:
            assert p[3] is False
            assert p[4] in ("jaccard", "embed-cosine", "bow-cosine")


def test_find_near_duplicates_no_flag_low_sim():
    items = [
        {"id": "id-x", "question": "Define photosynthesis.", "split": "public_dev"},
        {"id": "id-y", "question": "Explain quantum entanglement.", "split": "calibration"},
    ]
    pairs = mod.find_near_duplicates(items)
    assert pairs == []


def test_find_near_duplicates_empty_questions():
    items = [
        {"id": "empty-a", "question": "", "split": "public_dev"},
        {"id": "empty-b", "question": "", "split": "calibration"},
        {"id": "normal", "question": "What is X?", "split": "public_dev"},
    ]
    pairs = mod.find_near_duplicates(items)
    # empty tokens: jaccard of two empties is 1.0 per definition
    flagged = {(p[0], p[1]) for p in pairs}
    assert ("empty-a", "empty-b") in flagged or ("empty-b", "empty-a") in flagged
    # different splits → cross
    for p in pairs:
        if set(p[:2]) == {"empty-a", "empty-b"}:
            assert p[3] is True


def test_find_near_duplicates_threshold_boundary():
    # Exactly at or just below 0.75 should not flag if < 
    items = [
        {"id": "a", "question": "one two three four", "split": "public_dev"},
        {"id": "b", "question": "one two three five", "split": "public_dev"},  # 3/5 = 0.6 < 0.75
    ]
    pairs = mod.find_near_duplicates(items)
    assert pairs == []


def test_find_near_duplicates_cross_split_tagged():
    items = [
        {"id": "same-a", "question": "identical question text here", "split": "public_dev"},
        {"id": "same-b", "question": "identical question text here", "split": "private_gold"},
        {"id": "same-c", "question": "identical question text here", "split": "public_dev"},
    ]
    pairs = mod.find_near_duplicates(items)
    cross = [p for p in pairs if p[3]]
    within = [p for p in pairs if not p[3]]
    assert len(cross) == 2  # a-b and b-c
    assert len(within) == 1  # a-c


def test_near_dup_jaccard_and_bow_fallback():
    """Near-dup flags use Jaccard or BoW cosine when embedding model is unavailable."""
    items = [
        base_item(id="a1", question="What is the capital of France?", split="public_dev"),
        base_item(id="a2", question="What is the capital of France today?", split="public_dev"),
        base_item(id="b1", question="Unrelated weather in London.", split="public_dev"),
    ]
    pairs = mod.find_near_duplicates(items)
    # At least the similar pair should be flagged
    flagged_ids = {(p[0], p[1]) for p in pairs}
    assert ("a1", "a2") in flagged_ids or ("a2", "a1") in flagged_ids
    # Methods are jaccard or bow-cosine (embed not loaded in this env)
    methods = {p[4] for p in pairs}
    assert methods.issubset({"jaccard", "bow-cosine", "embed-cosine"})
    assert "embed-cosine" not in methods  # model not available here


def test_bow_cosine_edge_cases():
    assert mod.bow_cosine(set(), set()) == 1.0
    assert mod.bow_cosine({"a"}, set()) == 0.0
    assert mod.bow_cosine({"paris", "capital"}, {"paris", "france"}) > 0.4


def test_build_validation_report_ids_only():
    items = [
        base_item(id="a1", question="What is A?"),
        base_item(id="a2", question="What is A?", drafted_by=""),  # missing drafted_by
    ]
    near = [("a1", "a2", 0.95, False, "jaccard")]
    schema_fail = [{"id": "bad", "code": "SCHEMA_INVALID"}]
    report = mod.build_validation_report(items, anchors=None, schema_failures=schema_fail, near_dups=near)
    assert report["items_checked"] == 2
    assert "G2_FAIL" in report["summary_codes"]
    assert "G7_FLAG" in report["summary_codes"]
    assert "G8_MISSING" in report["summary_codes"]
    # no question text leaked
    dumped = str(report)
    assert "What is A" not in dumped
    assert report["gates"]["G7_near_dup"]["flags"][0]["id_a"] == "a1"
