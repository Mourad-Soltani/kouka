"""Unit tests for abstention, latency, and Week-1 metric stubs.

Raises harness coverage without provider calls. Smoke runner remains subprocess-based.
Expanded 2026-12-07 for Week 2 metrics coverage (2.7).
"""
from harness.metrics.abstention import abstention_tpr, abstention_fpr
from harness.metrics.latency import latency_p50, latency_p95
from harness.metrics.factscore import factscore
from harness.metrics.faithfulness import faithfulness_score


def test_abstention_tpr_perfect():
    assert abstention_tpr([True, True], [True, True]) == 1.0


def test_abstention_tpr_empty():
    assert abstention_tpr([], []) == 0.0


def test_abstention_tpr_partial():
    # 2 of 3 unanswerable correctly abstained
    abstained = [True, False, True, False]
    unanswerable = [True, True, True, False]
    assert abs(abstention_tpr(abstained, unanswerable) - 2 / 3) < 1e-9


def test_abstention_tpr_none_hit():
    assert abstention_tpr([False, False], [True, True]) == 0.0


def test_abstention_fpr():
    assert abstention_fpr([True, False], [True, True]) == 0.5


def test_abstention_fpr_zero():
    assert abstention_fpr([False, False], [True, True]) == 0.0


def test_abstention_fpr_all_false_positives():
    assert abstention_fpr([True, True], [True, True]) == 1.0


def test_abstention_fpr_empty_answerable():
    assert abstention_fpr([True], [False]) == 0.0


def test_latency_p50_p95():
    xs = [10.0, 20.0, 30.0, 40.0, 50.0]
    assert latency_p50(xs) == 30.0
    assert latency_p95(xs) >= 40.0
    assert latency_p50([]) == 0.0
    assert latency_p95([]) == 0.0


def test_factscore_faithfulness_stubs():
    assert factscore("a", ["s"]) == 0.0
    assert faithfulness_score("a", ["p"]) == 0.0
