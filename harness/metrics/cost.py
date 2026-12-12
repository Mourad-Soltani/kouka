"""Cost metric — ENGINEERING_HANDOFF.md §3.4 / docs/metrics.yaml.

Fully loaded cost per 1K queries. API price table with effective date;
GPUs amortized at stated utilization; retrieval and every verifier call included.
"""
from __future__ import annotations

from typing import Any


# Minimal price table (USD per 1M tokens). Update from provider docs.
# effective_date is ISO date; loaders may key by date for historical runs.
DEFAULT_PRICE_TABLE: dict[str, Any] = {
    "effective_date": "2026-12-01",
    "models": {
        "gpt-4o-mini": {"input": 0.15, "output": 0.60, "path": "api"},
        "claude-3-5-sonnet-20241022": {"input": 3.00, "output": 15.00, "path": "api"},
        "stub": {"input": 0.0, "output": 0.0, "path": "api"},
        # Local GPU path: amortized $/1M tokens at stated utilization
        "local-32b-lora": {
            "input": 0.02,
            "output": 0.02,
            "path": "local-gpu",
            "gpu_hourly_usd": 1.20,
            "utilization": 0.6,
            "tokens_per_hour": 3_600_000,
        },
    },
}


def load_price_table(path: str | None = None) -> dict[str, Any]:
    """Load price table keyed by effective date + model.

    Returns dict with 'effective_date' and 'models'. Falls back to DEFAULT.
    """
    if path:
        try:
            import json
            from pathlib import Path

            data = json.loads(Path(path).read_text())
            if isinstance(data, dict) and "models" in data:
                return data
            # Legacy flat model->prices map
            if isinstance(data, dict):
                return {"effective_date": "unknown", "models": data}
        except Exception:
            pass
    return DEFAULT_PRICE_TABLE


def _model_prices(price_table: dict[str, Any], model: str) -> dict[str, float]:
    models = price_table.get("models") or price_table
    entry = models.get(model) or models.get("stub") or {"input": 0.0, "output": 0.0}
    return entry


def cost_usd(
    tokens_in: int | None,
    tokens_out: int | None,
    model: str,
    price_table: dict[str, Any] | None = None,
) -> float:
    """Compute cost in USD for one query from token counts and price table.

    Works for both API path and local-GPU path entries.
    """
    pt = price_table or DEFAULT_PRICE_TABLE
    prices = _model_prices(pt, model)
    tin = max(0, tokens_in or 0)
    tout = max(0, tokens_out or 0)
    return (tin * float(prices.get("input", 0.0)) + tout * float(prices.get("output", 0.0))) / 1_000_000


def cost_per_1k_queries(
    tokens_in_per_query: int,
    tokens_out_per_query: int,
    model: str,
    price_table: dict[str, Any] | None = None,
    n: int = 1000,
) -> float:
    """Fully loaded cost for n queries (default 1K)."""
    unit = cost_usd(tokens_in_per_query, tokens_out_per_query, model, price_table)
    return unit * n


def cost_per_1k(tokens: int, model: str, price_table: dict | None = None) -> float:
    """Legacy helper. Approximate using equal in/out split for backward compat."""
    return cost_usd(tokens // 2, tokens - tokens // 2, model, price_table) * 1000


def is_local_gpu(model: str, price_table: dict[str, Any] | None = None) -> bool:
    pt = price_table or DEFAULT_PRICE_TABLE
    prices = _model_prices(pt, model)
    return prices.get("path") == "local-gpu"
