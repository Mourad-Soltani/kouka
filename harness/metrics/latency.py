"""Latency metric — ENGINEERING_HANDOFF.md §3.4 / docs/metrics.yaml.

end-to-end p50 and p95 per query, warm model, concurrency 1, hardware recorded.
"""
from __future__ import annotations


def latency_p50(latencies: list[float]) -> float:
    """Return p50 latency in milliseconds."""
    if not latencies:
        return 0.0
    s = sorted(latencies)
    return float(s[len(s) // 2])


def latency_p95(latencies: list[float]) -> float:
    """Return p95 latency in milliseconds.

    Uses nearest-rank: index = min(n-1, floor(0.95 * n)).
    """
    if not latencies:
        return 0.0
    s = sorted(latencies)
    idx = min(len(s) - 1, int(0.95 * len(s)))
    return float(s[idx])


def latency_summary(latencies: list[float]) -> dict[str, float]:
    """p50 / p95 summary for a fixture or run."""
    return {"p50_ms": latency_p50(latencies), "p95_ms": latency_p95(latencies)}
