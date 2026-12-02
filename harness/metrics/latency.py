"""Latency metric — ENGINEERING_HANDOFF.md §3.4.

end-to-end p50 and p95 per query, warm model, concurrency 1, hardware recorded.
"""
from __future__ import annotations


def latency_p50(latencies: list[float]) -> float:
    """Return p50 latency in milliseconds."""
    if not latencies:
        return 0.0
    s = sorted(latencies)
    return s[len(s) // 2]


def latency_p95(latencies: list[float]) -> float:
    """Return p95 latency in milliseconds. Stub-compatible for Week 1."""
    if not latencies:
        return 0.0
    s = sorted(latencies)
    idx = min(len(s) - 1, int(0.95 * len(s)))
    return s[idx]
