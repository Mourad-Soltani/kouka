"""Tests for local Qwen and judge adapters (Handoff 2.5)."""
from harness.adapters.local_qwen_adapter import LocalQwenAdapter
from harness.adapters.judge_adapter import PrimaryJudgeAdapter, SecondaryJudgeAdapter


def test_local_qwen_stub_returns_model_response():
    adapter = LocalQwenAdapter(stub=True)
    resp = adapter.generate("What is the capital of France?", ["Paris is the capital."])
    assert resp.text
    assert resp.parse_status == "ok"
    assert "stub" in (resp.model_snapshot or "")
    assert resp.params.get("backend") == "vllm"


def test_primary_judge_stub():
    adapter = PrimaryJudgeAdapter(stub=True)
    resp = adapter.generate("claim: Paris is capital", ["passage"])
    assert resp.text in ("SUPPORTED", "UNKNOWN")
    assert resp.params.get("family") == "primary-third"


def test_secondary_judge_stub():
    adapter = SecondaryJudgeAdapter(stub=True)
    resp = adapter.generate("claim", [])
    assert resp.parse_status == "ok"
    assert resp.params.get("family") == "secondary-fourth"


def test_local_qwen_empty_inputs():
    adapter = LocalQwenAdapter(stub=True)
    resp = adapter.generate("", [])
    assert resp.parse_status == "ok"
    assert resp.text is not None
