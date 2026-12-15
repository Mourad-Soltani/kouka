"""Tests for latency p50 / p95 on fixtures (E2)."""
from __future__ import annotations

from harness.metrics.latency import latency_p50, latency_p95, latency_summary

# Fixture: 20 synthetic end-to-end latencies (ms), warm model, concurrency 1
FIXTURE_LATENCIES = [
    120.0, 130.0, 140.0, 150.0, 155.0,
    160.0, 165.0, 170.0, 175.0, 180.0,
    185.0, 190.0, 200.0, 210.0, 220.0,
    230.0, 250.0, 280.0, 320.0, 400.0,
]


def test_p50_empty():
    assert latency_p50([]) == 0.0


def test_p95_empty():
    assert latency_p95([]) == 0.0


def test_p50_on_fixture():
    # sorted mid of 20 = index 10 → 185.0
    assert latency_p50(FIXTURE_LATENCIES) == 185.0


def test_p95_on_fixture():
    # idx = min(19, int(0.95*20)=19) → 400.0
    assert latency_p95(FIXTURE_LATENCIES) == 400.0


def test_p95_small_list():
    vals = [10.0, 20.0, 30.0, 40.0]
    # idx = min(3, int(0.95*4)=3) → 40.0
    assert latency_p95(vals) == 40.0


def test_summary():
    s = latency_summary(FIXTURE_LATENCIES)
    assert s["p50_ms"] == 185.0
    assert s["p95_ms"] == 400.0


def test_p50_single_item():
    assert latency_p50([42.0]) == 42.0


def test_p95_single_item():
    assert latency_p95([42.0]) == 42.0


def test_p50_unsorted():
    assert latency_p50([300.0, 100.0, 200.0]) == 200.0
