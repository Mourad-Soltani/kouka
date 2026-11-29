"""Latency metrics — Week 1 scaffold.

Reports p50 / p95 latency with hardware accounting.
"""

def latency_p95(latencies: list[float]) -> float:
    """Return p95 latency in seconds. Stub for Week 1."""
    if not latencies:
        return 0.0
    return sorted(latencies)[int(0.95 * len(latencies))]
