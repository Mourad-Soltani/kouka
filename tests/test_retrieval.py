"""Tests for hybrid retrieval skeleton (Handoff 2.1, public fixtures only)."""
from __future__ import annotations

import sys
from pathlib import Path

# Allow import of reliability-core as reliability_core
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "reliability-core"))

from retrieval import HybridRetriever  # type: ignore[import]


PUBLIC_FIXTURES = [
    {"id": "geo-facts#capitals", "text": "Paris is the capital of France. Berlin is the capital of Germany."},
    {"id": "geo-facts#rivers", "text": "The Seine runs through Paris. The Spree runs through Berlin."},
    {"id": "unrelated#weather", "text": "It was rainy in London yesterday."},
]


def test_hybrid_ranks_relevant_first() -> None:
    r = HybridRetriever(PUBLIC_FIXTURES, top_k=2)
    hits = r.retrieve("capital of France")
    assert len(hits) == 2
    assert hits[0]["id"] == "geo-facts#capitals"
    assert hits[0]["score"] > 0


def test_empty_index_returns_empty() -> None:
    r = HybridRetriever([])
    assert r.retrieve("anything") == []


def test_weights_honored() -> None:
    r = HybridRetriever(PUBLIC_FIXTURES, bm25_weight=0.4, dense_weight=0.6)
    assert r.bm25_weight == 0.4
    assert r.dense_weight == 0.6
