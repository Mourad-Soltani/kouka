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


def test_openai_stub_long_input():
    a = OpenAIAdapter(stub=True)
    long_q = "What is the capital? " * 50
    r = a.generate(long_q, ["passage " * 20])
    assert r.parse_status == "ok"
    assert r.tokens_in > 10
    assert r.cost_usd == 0.0


def test_anthropic_stub_unicode():
    a = AnthropicAdapter(stub=True)
    r = a.generate("Quelle est la capitale de la France? 🇫🇷", ["Paris est la capitale."])
    assert r.parse_status == "ok"
    assert isinstance(r.text, str)
    assert r.raw_sha256 is not None


def test_openai_stub_special_chars():
    a = OpenAIAdapter(stub=True)
    r = a.generate('{"weird": "input"}', None)
    assert r.parse_status == "ok"
    assert r.retries == 0


def test_openai_stub_very_long_unicode():
    a = OpenAIAdapter(stub=True)
    long_unicode = "café " * 100 + "日本語" * 20
    r = a.generate(long_unicode, ["passage with émojis 🚀"])
    assert r.parse_status == "ok"
    assert r.tokens_in > 0
    assert isinstance(r.raw_sha256, str)


def test_anthropic_stub_empty_question_with_passages():
    a = AnthropicAdapter(stub=True)
    r = a.generate("", ["some passage"])
    assert r.parse_status == "ok"
    assert r.retries == 0
