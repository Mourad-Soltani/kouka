"""Unit tests for pure row-building helper in harness.runner (coverage climb)."""
from __future__ import annotations

from harness.runner import build_result_row


class DummyResp:
    def __init__(self):
        self.text = "Paris"
        self.parse_status = "ok"
        self.raw_sha256 = "abc123"
        self.tokens_in = 10
        self.tokens_out = 5
        self.latency_ms = 12.5
        self.cost_usd = 0.001


def test_build_result_row_smoke():
    item = {"id": "ph-1", "split": "placeholder", "placeholder": True, "question": "capital?"}
    resp = DummyResp()
    row = build_result_row(item, resp, "c2", "m1", "openai-stub", 0)
    assert row["item_id"] == "ph-1"
    assert row["condition"] == "c2"
    assert row["model"] == "m1"
    assert row["adapter"] == "openai-stub"
    assert row["run_index"] == 0
    assert row["parse_status"] == "ok"
    assert row["placeholder"] is True
    assert row["answer_text"] == "Paris"
    assert row["raw_sha256"] == "abc123"
    assert row["metrics"]["cost_usd"] == 0.001
    assert row["metrics"]["latency_ms"] == 12.5
    assert row["metrics"]["correctness"] is None


def test_build_result_row_missing_fields():
    item = {"id": "x"}
    class Minimal:
        pass
    row = build_result_row(item, Minimal(), "c1", "m2", "anthropic-stub", 1)
    assert row["item_id"] == "x"
    assert row["split"] is None
    assert row["placeholder"] is False
    assert row["answer_text"] is None
    assert row["metrics"]["cost_usd"] == 0.0
