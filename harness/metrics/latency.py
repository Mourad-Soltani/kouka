"""Latency metric — ENGINEERING_HANDOFF.md §3.4.

end-to-end p50 and p95 per query, warm model, concurrency 1, hardware recorded.
"""
def latency_p95(latencies: list[float]) -> float:
    """Return p95 latency in seconds. Stub for Week 1."""
    if not latencies:
        return 0.0
    return sorted(latencies)[int(0.95 * len(latencies))]
