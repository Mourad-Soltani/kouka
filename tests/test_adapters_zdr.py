"""E6: ZDR path tests for openai and anthropic adapters."""
from __future__ import annotations

import os
import pytest

from harness.adapters.openai_adapter import OpenAIAdapter, NotConfiguredForBaseline
from harness.adapters.anthropic_adapter import AnthropicAdapter


def test_openai_stub_smoke_ok():
    a = OpenAIAdapter(stub=True, mode="smoke")
    r = a.generate("What is the capital of France?")
    assert r.parse_status == "ok"
    assert "stub" in (r.params or {})


def test_openai_baseline_without_zdr_raises(monkeypatch):
    monkeypatch.delenv("OPENAI_ZDR_ENABLED", raising=False)
    # Simulate key present so stub stays False and ZDR gate fires
    monkeypatch.setenv("OPENAI_API_KEY", "sk-test-fake")
    with pytest.raises(NotConfiguredForBaseline):
        OpenAIAdapter(stub=False, mode="baseline", require_zdr=True)


def test_openai_baseline_with_zdr_flag_constructs(monkeypatch):
    monkeypatch.setenv("OPENAI_ZDR_ENABLED", "true")
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    a = OpenAIAdapter(stub=True, mode="baseline", require_zdr=True)
    assert a._zdr_configured is True
    r = a.generate("hello")
    assert r.parse_status == "ok"


def test_anthropic_baseline_without_zdr_raises(monkeypatch):
    monkeypatch.delenv("ANTHROPIC_ZDR_ENABLED", raising=False)
    monkeypatch.setenv("ANTHROPIC_API_KEY", "sk-ant-fake")
    with pytest.raises(NotConfiguredForBaseline):
        AnthropicAdapter(stub=False, mode="baseline", require_zdr=True)


def test_anthropic_stub_ok():
    a = AnthropicAdapter(stub=True, mode="smoke")
    r = a.generate("What is the capital of France?")
    assert r.parse_status == "ok"


def test_openai_empty_question_and_passages():
    """Edge: empty question and empty passages still return schema-valid response."""
    a = OpenAIAdapter(stub=True, mode="smoke")
    r = a.generate("", [])
    assert r.parse_status == "ok"
    assert isinstance(r.text, str)
    assert r.tokens_in >= 0


def test_openai_zdr_header_stub():
    """ZDR header construction when flag is set (stub path)."""
    a = OpenAIAdapter(stub=True, mode="baseline", require_zdr=True)
    # Force the internal flag for the test
    a._zdr_configured = True
    headers = a._zdr_headers()
    assert a.ZDR_HEADER in headers
    assert headers[a.ZDR_HEADER] == a.ZDR_VALUE
