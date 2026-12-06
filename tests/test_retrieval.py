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


def test_compute_config_hash_deterministic() -> None:
    from retrieval import compute_retriever_config_hash  # type: ignore[import]
    h1 = compute_retriever_config_hash()
    h2 = compute_retriever_config_hash()
    assert h1 == h2
    assert len(h1) == 64
    assert all(c in "0123456789abcdef" for c in h1)


def test_five_known_queries_top8() -> None:
    """Handoff 2.3: 5 known queries retrieve expected passage in top-8."""
    fixtures = PUBLIC_FIXTURES + [
        {"id": "geo-facts#europe", "text": "France is in Europe. Germany is in Europe."},
        {"id": "geo-facts#cities", "text": "Paris and Berlin are major European cities."},
    ]
    r = HybridRetriever(fixtures, top_k=8)
    queries = [
        ("capital of France", "geo-facts#capitals"),
        ("Seine river", "geo-facts#rivers"),
        ("capital of Germany", "geo-facts#capitals"),
        ("Europe", "geo-facts#europe"),
        ("Paris", "geo-facts#capitals"),
    ]
    for q, expected_id in queries:
        hits = r.retrieve(q)
        ids = [h["id"] for h in hits]
        assert expected_id in ids, f"{q} did not retrieve {expected_id} in {ids}"
