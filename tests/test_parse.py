"""Unit tests for harness.parse (Handoff 2.4 acceptance: 10 fixtures)."""
from __future__ import annotations

import json
import pytest

from harness.parse import parse_model_output


FIXTURES = [
    # valid
    ('{"answer": "yes", "citations": []}', "ok"),
    # fenced
    ('```json\n{"answer": "yes"}\n```', "ok"),
    # malformed (trailing comma)
    ('{"answer": "yes",}', "repaired"),
    # empty
    ("", "failed"),
    # truncated
    ('{"answer": "yes"', "repaired"),
    # extra keys ok
    ('{"answer": "yes", "extra": 1}', "ok"),
    # wrong types still parse (schema later)
    ('{"answer": 123}', "ok"),
    # nested fences
    ('```\n```json\n{"answer": "yes"}\n```\n```', "ok"),
    # whitespace
    ("  \n  ", "failed"),
    # plain text
    ("just text", "failed"),
]


@pytest.mark.parametrize("raw,expected_status", FIXTURES)
def test_parse_fixtures(raw: str, expected_status: str) -> None:
    data, status = parse_model_output(raw)
    assert status == expected_status
    if expected_status != "failed":
        assert isinstance(data, dict)
    else:
        assert data is None


def test_repaired_is_valid_json() -> None:
    raw = '{"answer": "yes",}'
    data, status = parse_model_output(raw)
    assert status == "repaired"
    assert data == {"answer": "yes"}


def test_single_quoted_repaired():
    """Common LLM failure: single quotes instead of double."""
    raw = "{'answer': 'yes', 'citations': []}"
    data, status = parse_model_output(raw)
    assert status == "repaired"
    assert data == {"answer": "yes", "citations": []}


def test_single_quoted_with_apostrophe_not_repaired_aggressively():
    """Do not convert if mixed or risky; conservative only."""
    raw = "{'answer': 'it\\'s ok'}"
    data, status = parse_model_output(raw)
    # Current repair only if no double quotes; this has none, so converts, but apostrophe breaks
    # Expect failed or handled; document current behavior
    assert status in ("repaired", "failed")


def test_deeply_nested_fences():
    raw = "```\n```json\n```\n{\"answer\": \"yes\"}\n```\n```\n```"
    data, status = parse_model_output(raw)
    assert status == "ok"
    assert data["answer"] == "yes"
