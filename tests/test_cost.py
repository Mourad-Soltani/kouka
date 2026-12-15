"""Tests for cost metric: price-table loader, API path, local-GPU path (E2)."""
from __future__ import annotations

import json
from pathlib import Path

from harness.metrics.cost import (
    DEFAULT_PRICE_TABLE,
    cost_per_1k_queries,
    cost_usd,
    is_local_gpu,
    load_price_table,
)


def test_default_table_has_effective_date():
    pt = load_price_table()
    assert "effective_date" in pt
    assert pt["effective_date"] >= "2026-12-01"
    assert "gpt-4o-mini" in pt["models"]


def test_cost_usd_stub_zero():
    assert cost_usd(100, 50, "stub") == 0.0


def test_cost_usd_api_path_gpt():
    # 1M input tokens * 0.15 / 1M = 0.15
    c = cost_usd(1_000_000, 0, "gpt-4o-mini")
    assert abs(c - 0.15) < 1e-9
    assert not is_local_gpu("gpt-4o-mini")


def test_cost_usd_local_gpu_path():
    c = cost_usd(1_000_000, 0, "local-32b-lora")
    assert abs(c - 0.02) < 1e-9
    assert is_local_gpu("local-32b-lora")


def test_cost_per_1k_queries():
    # 1000 queries * (500 in + 200 out) on stub = 0
    assert cost_per_1k_queries(500, 200, "stub") == 0.0
    # gpt-4o-mini: 1000 * ((500*0.15 + 200*0.60)/1e6) = 1000 * 0.000195 = 0.195
    c = cost_per_1k_queries(500, 200, "gpt-4o-mini")
    assert abs(c - 0.195) < 1e-9


def test_missing_model_falls_back_to_stub():
    assert cost_usd(100, 100, "unknown-model") == 0.0


def test_load_price_table_from_file(tmp_path: Path):
    data = {
        "effective_date": "2026-11-15",
        "models": {"custom": {"input": 1.0, "output": 2.0, "path": "api"}},
    }
    p = tmp_path / "prices.json"
    p.write_text(json.dumps(data))
    pt = load_price_table(str(p))
    assert pt["effective_date"] == "2026-11-15"
    assert abs(cost_usd(1_000_000, 0, "custom", pt) - 1.0) < 1e-9


def test_cost_usd_zero_tokens():
    assert cost_usd(0, 0, "gpt-4o-mini") == 0.0
    assert cost_usd(None, None, "gpt-4o-mini") == 0.0


def test_cost_usd_negative_tokens_treated_as_zero():
    # Defensive: negative counts should not produce negative cost
    assert cost_usd(-10, -5, "gpt-4o-mini") == 0.0


def test_cost_usd_zero_tokens():
    assert cost_usd(0, 0, "gpt-4o-mini") == 0.0


def test_cost_per_1k_zero_tokens():
    assert cost_per_1k_queries(0, 0, "gpt-4o-mini") == 0.0
