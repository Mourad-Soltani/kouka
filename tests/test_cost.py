"""Tests for cost metric with price-table loader (B3)."""
from harness.metrics.cost import cost_usd, load_price_table, DEFAULT_PRICE_TABLE


def test_default_table_loads():
    pt = load_price_table()
    assert "gpt-4o-mini" in pt
    assert pt["gpt-4o-mini"]["input"] > 0


def test_cost_usd_stub_zero():
    assert cost_usd(100, 50, "stub") == 0.0


def test_cost_usd_gpt():
    # 1M in * 0.15 + 0 out = 0.15
    c = cost_usd(1_000_000, 0, "gpt-4o-mini")
    assert abs(c - 0.15) < 1e-9


def test_missing_model_falls_back():
    assert cost_usd(100, 100, "unknown-model") == 0.0


def test_load_price_table_invalid_path():
    pt = load_price_table("/nonexistent/price_table.json")
    assert pt == DEFAULT_PRICE_TABLE


def test_load_price_table_invalid_json(tmp_path):
    bad = tmp_path / "bad.json"
    bad.write_text("not json")
    pt = load_price_table(str(bad))
    assert pt == DEFAULT_PRICE_TABLE
