"""Tests for hybrid retrieval (Handoff 2.1 / 2.3, public fixtures only)."""
from __future__ import annotations

import sys
from pathlib import Path

# Allow import of reliability-core as reliability_core
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "reliability-core"))

from retrieval import HybridRetriever, RRF_K  # type: ignore[import]


PUBLIC_FIXTURES = [
    {"id": "geo-facts#capitals", "text": "Paris is the capital of France. Berlin is the capital of Germany."},
    {"id": "geo-facts#rivers", "text": "The Seine runs through Paris. The Spree runs through Berlin."},
    {"id": "unrelated#weather", "text": "It was rainy in London yesterday."},
    {"id": "geo-facts#europe", "text": "France is in Europe. Germany is in Europe."},
    {"id": "law#bank", "text": "A national bank is chartered by the federal government."},
    {"id": "chem#elements", "text": "Hydrogen is H. Oxygen is O. Carbon is C."},
    {"id": "chem#compounds", "text": "Water is H2O. Carbon dioxide is CO2."},
    {"id": "finance#rates", "text": "The federal funds rate is set by the Federal Reserve."},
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
    assert r.rrf_k == RRF_K


def test_rrf_deterministic_and_top8() -> None:
    r = HybridRetriever(PUBLIC_FIXTURES)
    hits1 = r.retrieve("capital of France")
    hits2 = r.retrieve("capital of France")
    assert [h["id"] for h in hits1] == [h["id"] for h in hits2]
    assert len(hits1) <= 8


def test_five_known_queries_top8() -> None:
    """Handoff 2.3: 5 known queries retrieve the expected passage in top-8."""
    r = HybridRetriever(PUBLIC_FIXTURES, top_k=8)
    cases = [
        ("capital of France", "geo-facts#capitals"),
        ("Seine river Paris", "geo-facts#rivers"),
        ("Berlin capital", "geo-facts#capitals"),
        ("national bank charter", "law#bank"),
        ("France Europe", "geo-facts#europe"),
    ]
    for query, expected_id in cases:
        hits = r.retrieve(query)
        ids = [h["id"] for h in hits]
        assert expected_id in ids, f"query={query!r} expected {expected_id} in {ids}"


def test_additional_known_queries_top8() -> None:
    """Expanded 2.3 coverage: more domain patterns (chem, finance)."""
    r = HybridRetriever(PUBLIC_FIXTURES, top_k=8)
    cases = [
        ("hydrogen symbol", "chem#elements"),
        ("water formula H2O", "chem#compounds"),
        ("federal funds rate", "finance#rates"),
        ("oxygen element", "chem#elements"),
        ("carbon dioxide", "chem#compounds"),
    ]
    for query, expected_id in cases:
        hits = r.retrieve(query)
        ids = [h["id"] for h in hits]
        assert expected_id in ids, f"query={query!r} expected {expected_id} in {ids}"


def test_config_hash_deterministic() -> None:
    """Handoff 2.2 stub: config hash is stable."""
    from retrieval import compute_retriever_config_hash  # type: ignore
    h1 = compute_retriever_config_hash()
    h2 = compute_retriever_config_hash()
    assert h1 == h2
    assert len(h1) == 64
    assert h1 != "missing"


def test_retriever_config_hash_includes_components() -> None:
    """Handoff 2.2: hash incorporates config + embedding + index + corpus_version."""
    from retrieval import compute_retriever_config_hash  # type: ignore[import]
    h1 = compute_retriever_config_hash()
    h2 = compute_retriever_config_hash(embedding_revision="other")
    assert h1 != h2
    assert len(h1) == 64
    # same inputs reproduce
    assert compute_retriever_config_hash() == h1
