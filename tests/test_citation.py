"""Unit tests for citation precision / recall / mapping (E1 acceptance).

Fixtures cover: precision, recall, mapping, abstain-excluded, wrong-source,
partial, multi-citation, re-mapped. Each sub-metric has a dedicated test.
"""
from __future__ import annotations

from harness.metrics.citation import (
    citation_precision,
    citation_recall,
    claim_source_mapping_score,
    score_citation_row,
)

# --- Fixtures (hand-scored, public IDs only) ---------------------------------

FIX_REQUIRED = ["geo-facts#capitals"]
FIX_ACCEPTABLE = ["geo-facts#capitals", "geo-facts#europe"]
FIX_MULTI_REQUIRED = ["geo-facts#capitals", "geo-facts#rivers"]
FIX_MULTI_ACCEPTABLE = ["geo-facts#capitals", "geo-facts#rivers", "geo-facts#europe"]


# --- Precision ---------------------------------------------------------------

def test_precision_empty_model_citations():
    assert citation_precision([], FIX_ACCEPTABLE) == 0.0


def test_precision_all_correct():
    cites = ["geo-facts#capitals", "geo-facts#europe"]
    assert citation_precision(cites, FIX_ACCEPTABLE) == 1.0


def test_precision_partial():
    cites = ["geo-facts#capitals", "geo-facts#wrong", "geo-facts#europe"]
    assert abs(citation_precision(cites, FIX_ACCEPTABLE) - 2 / 3) < 1e-9


def test_precision_wrong_source():
    """Wrong-source fixture: every citation outside acceptable → 0."""
    cites = ["other-doc#s1", "noise#x"]
    assert citation_precision(cites, FIX_ACCEPTABLE) == 0.0


def test_precision_multi_citation():
    cites = ["geo-facts#capitals", "geo-facts#rivers", "geo-facts#europe"]
    assert citation_precision(cites, FIX_MULTI_ACCEPTABLE) == 1.0


# --- Recall ------------------------------------------------------------------

def test_recall_nothing_required():
    assert citation_recall(["geo-facts#capitals"], []) == 1.0


def test_recall_full():
    model = ["geo-facts#capitals", "geo-facts#europe"]
    assert citation_recall(model, FIX_REQUIRED) == 1.0


def test_recall_partial():
    model = ["geo-facts#capitals"]
    assert abs(citation_recall(model, FIX_MULTI_REQUIRED) - 0.5) < 1e-9


def test_recall_zero():
    assert citation_recall([], FIX_REQUIRED) == 0.0


def test_recall_multi_citation_complete():
    model = ["geo-facts#capitals", "geo-facts#rivers", "extra#z"]
    assert citation_recall(model, FIX_MULTI_REQUIRED) == 1.0


# --- Abstain-excluded (row scoring) ------------------------------------------

def test_abstain_excluded_precision_and_recall_zero_on_answerable():
    """On answerable items, abstention scores 0 on citation P and R."""
    cites = ["geo-facts#capitals"]
    assert citation_precision(cites, FIX_ACCEPTABLE, abstained=True, answerable=True) == 0.0
    assert citation_recall(cites, FIX_REQUIRED, abstained=True, answerable=True) == 0.0


def test_parse_failed_treated_as_abstain_via_row():
    row = score_citation_row(
        ["geo-facts#capitals"],
        FIX_REQUIRED,
        FIX_ACCEPTABLE,
        parse_failed=True,
        answerable=True,
    )
    assert row["precision"] == 0.0
    assert row["recall"] == 0.0


def test_abstain_on_unanswerable_does_not_force_zero():
    """Unanswerable path: citation not the primary score; abstain flag does not zero if answerable=False."""
    # When answerable=False, abstained should not force 0 via the answerable gate.
    cites = ["geo-facts#capitals"]
    assert citation_precision(cites, FIX_ACCEPTABLE, abstained=True, answerable=False) == 1.0


# --- Claim-to-source mapping (secondary) -------------------------------------

def test_mapping_all_correct():
    mapping = {"c1": "geo-facts#capitals", "c2": "geo-facts#europe"}
    assert claim_source_mapping_score(mapping, FIX_ACCEPTABLE) == 1.0


def test_mapping_partial_and_unmapped():
    mapping = {"c1": "geo-facts#capitals", "c2": None, "c3": "wrong#x"}
    assert abs(claim_source_mapping_score(mapping, FIX_ACCEPTABLE) - 1 / 3) < 1e-9


def test_mapping_empty():
    assert claim_source_mapping_score({}, FIX_ACCEPTABLE) == 0.0


def test_mapping_re_mapped():
    """Re-mapped fixture: claim originally wrong, corrected to acceptable source."""
    before = {"c1": "noise#old"}
    after = {"c1": "geo-facts#capitals"}
    assert claim_source_mapping_score(before, FIX_ACCEPTABLE) == 0.0
    assert claim_source_mapping_score(after, FIX_ACCEPTABLE) == 1.0


# --- Integrated row helper ---------------------------------------------------

def test_score_citation_row_happy_path():
    row = score_citation_row(
        ["geo-facts#capitals", "geo-facts#europe"],
        FIX_REQUIRED,
        FIX_ACCEPTABLE,
    )
    assert row["precision"] == 1.0
    assert row["recall"] == 1.0


def test_precision_empty_acceptable():
    """No acceptable citations → precision 0 even if model cites something."""
    assert citation_precision(["any#cite"], []) == 0.0


def test_recall_duplicates_in_model():
    """Duplicate citations in model output still count as one hit for recall."""
    model = ["geo-facts#capitals", "geo-facts#capitals"]
    assert citation_recall(model, FIX_REQUIRED) == 1.0


def test_score_citation_row_unanswerable_ignores_citations():
    """Unanswerable items: citation scores not forced to zero by abstain flag alone."""
    row = score_citation_row(
        ["geo-facts#capitals"],
        FIX_REQUIRED,
        FIX_ACCEPTABLE,
        abstained=True,
        answerable=False,
    )
    assert row["precision"] == 1.0
    assert row["recall"] == 1.0
