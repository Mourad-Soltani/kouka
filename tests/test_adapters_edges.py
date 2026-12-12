"""Additional adapter edge-case unit tests (Week 2 idle coverage).

Covers empty/malformed inputs on stub path and ModelResponse defaults.
No live API calls. Aligns with Handoff 2.5 adapter expansion.
"""
from __future__ import annotations

from harness.adapters.base import ModelResponse
from harness.adapters.openai_adapter import OpenAIAdapter
from harness.adapters.anthropic_adapter import AnthropicAdapter


def test_model_response_defaults():
    """ModelResponse constructs with safe defaults."""
    r = ModelResponse(text="hello")
    assert r.parse_status == "ok"
    assert r.retries == 0
    assert r.params == {}
    assert r.tokens_in is None
    assert r.cost_usd is None


def test_openai_stub_empty_question():
    a = OpenAIAdapter(stub=True)
    r = a.generate("", None)
    assert r.parse_status == "ok"
    assert r.retries == 0
    assert isinstance(r.text, str)
    assert r.raw_sha256 is not None


def test_anthropic_stub_empty_passages():
    a = AnthropicAdapter(stub=True)
    r = a.generate("capital of France?", [])
    assert r.parse_status == "ok"
    assert r.retries == 0
    assert r.tokens_in >= 0


def test_openai_stub_none_tokens_safe():
    a = OpenAIAdapter(stub=True)
    r = a.generate("test")
    # Stub always sets integer token counts
    assert isinstance(r.tokens_in, int)
    assert isinstance(r.tokens_out, int)
    assert r.cost_usd == 0.0
