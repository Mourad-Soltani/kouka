"""Validate sample item against schema and basic metric stubs."""
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def test_sample_item_loads():
    item = json.loads((ROOT / "evalset" / "sample_item.json").read_text())
    assert item["id"]
    assert item["answerable"] is True
    assert item["required_citations"]
    assert set(item["required_citations"]).issubset(set(item["acceptable_citations"]))


def test_citation_metrics():
    from harness.metrics.citation import citation_precision, citation_recall

    assert citation_precision(["a#1", "b#2"], ["a#1", "c#3"]) == 0.5
    assert citation_recall(["a#1"], ["a#1", "b#2"]) == 0.5
    assert citation_recall([], []) == 1.0


def test_correctness_exact():
    from harness.metrics.correctness import correctness_score

    assert correctness_score("Paris", "Paris") == 1.0
    assert correctness_score("paris", "Paris", ["Paris"]) == 1.0
    assert correctness_score("London", "Paris") == 0.0
    assert correctness_score("Paris", "Paris", abstained=True) == 0.0


def test_model_response_schema():
    from harness.adapters.base import ModelResponse

    r = ModelResponse(text="Paris", parse_status="ok", tokens_in=10, tokens_out=2)
    assert r.text == "Paris"
    assert r.retries == 0
