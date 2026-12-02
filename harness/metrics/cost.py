"""Cost metric — ENGINEERING_HANDOFF.md §3.4.

fully loaded cost per 1K queries. API price table with effective date; GPUs amortized at stated utilization; retrieval and every verifier call included.
"""
from __future__ import annotations

from typing import Any


# Minimal price table (USD per 1M tokens). Update from provider docs; effective 2026-12.
# Loaded so tests and smoke can compute non-zero costs without network.
DEFAULT_PRICE_TABLE: dict[str, dict[str, float]] = {
    "gpt-4o-mini": {"input": 0.15, "output": 0.60},
    "claude-3-5-sonnet-20241022": {"input": 3.00, "output": 15.00},
    "stub": {"input": 0.0, "output": 0.0},
}


def load_price_table(path: str | None = None) -> dict[str, dict[str, float]]:
    """Load price table. Falls back to DEFAULT_PRICE_TABLE if path missing or invalid."""
    if path:
        try:
            import json
            from pathlib import Path

            data = json.loads(Path(path).read_text())
            if isinstance(data, dict):
                return data
        except Exception:
            pass
    return DEFAULT_PRICE_TABLE


def cost_usd(
    tokens_in: int | None,
    tokens_out: int | None,
    model: str,
    price_table: dict[str, dict[str, float]] | None = None,
) -> float:
    """Compute cost in USD for one query from token counts and price table."""
    pt = price_table or DEFAULT_PRICE_TABLE
    prices = pt.get(model, pt.get("stub", {"input": 0.0, "output": 0.0}))
    tin = tokens_in or 0
    tout = tokens_out or 0
    # Prices are per 1M tokens
    return (tin * prices.get("input", 0.0) + tout * prices.get("output", 0.0)) / 1_000_000


def cost_per_1k(tokens: int, model: str, price_table: dict | None = None) -> float:
    """Legacy helper. Approximate using equal in/out split for backward compat."""
    # Prefer cost_usd when token split known
    return cost_usd(tokens // 2, tokens - tokens // 2, model, price_table) * 1000
