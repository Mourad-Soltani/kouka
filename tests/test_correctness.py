"""Unit tests for correctness metric (ENGINEERING_HANDOFF.md §3.4).

Covers exact-match shortcut, variants, abstention / parse-fail zeroing,
and answerable-only rule. Public fixtures only.
"""
from __future__ import annotations

from harness.metrics.correctness import exact_match, correctness_score


def test_exact_match_identical():
    assert exact_match("Paris", "Paris") == 1.0


def test_exact_match_case_and_whitespace():
    assert exact_match("  paris  ", "Paris") == 1.0


def test_exact_match_with_variants():
    assert exact_match("The capital is Paris", "Paris", ["The capital is Paris", "Paris, France"]) == 1.0


def test_exact_match_no_match():
    assert exact_match("London", "Paris", ["Paris, France"]) == 0.0


def test_correctness_happy_path():
    assert correctness_score("Paris", "Paris") == 1.0


def test_correctness_variants():
    assert correctness_score("Paris, France", "Paris", ["Paris, France"]) == 1.0


def test_correctness_abstained_zeros():
    assert correctness_score("Paris", "Paris", abstained=True) == 0.0


def test_correctness_parse_failed_zeros():
    assert correctness_score("Paris", "Paris", parse_status="failed") == 0.0


def test_correctness_no_gold_zeros():
    assert correctness_score("Paris", None) == 0.0


def test_correctness_wrong_answer():
    assert correctness_score("London", "Paris") == 0.0


def test_exact_match_empty_strings():
    assert exact_match("", "") == 1.0
    assert exact_match("   ", "") == 1.0
    assert exact_match("Paris", "") == 0.0


def test_exact_match_none_variants_ignored():
    assert exact_match("Paris", "Paris", None) == 1.0


def test_correctness_empty_prediction():
    assert correctness_score("", "Paris") == 0.0
    assert correctness_score("Paris", "Paris", parse_status="ok") == 1.0
