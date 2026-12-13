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


def test_local_qwen_none_passages():
    """None passages treated as empty list."""
    adapter = LocalQwenAdapter(stub=True)
    resp = adapter.generate("test question", None)
    assert resp.parse_status == "ok"
    assert resp.tokens_in >= 0
    assert resp.cost_usd == 0.0


def test_judge_none_passages():
    adapter = PrimaryJudgeAdapter(stub=True)
    resp = adapter.generate("test claim", None)
    assert resp.parse_status == "ok"
    assert resp.params.get("family") == "primary-third"


def test_local_qwen_real_path_not_implemented():
    """Real path raises until GPU/vLLM wiring (Week 4+)."""
    adapter = LocalQwenAdapter(stub=False)
    # Constructor forces stub if no VLLM_MODEL_PATH; force override for test
    adapter.stub = False
    try:
        adapter.generate("q")
        assert False, "should raise"
    except NotImplementedError:
        pass
