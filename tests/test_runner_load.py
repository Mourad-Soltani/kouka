"""Unit tests for load_items and build_result_row edge cases (coverage climb)."""
from __future__ import annotations

import json
from pathlib import Path
from unittest.mock import MagicMock, patch

from harness.runner import load_items, build_result_row


def test_load_items_jsonl(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    eval_dir = tmp_path / "evalset"
    eval_dir.mkdir()
    items = [{"id": "a", "question": "q1"}, {"id": "b", "question": "q2"}]
    (eval_dir / "placeholder.jsonl").write_text("\n".join(json.dumps(i) for i in items) + "\n")
    loaded = load_items("placeholder")
    assert len(loaded) == 2
    assert loaded[0]["id"] == "a"


def test_load_items_json_sample(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    eval_dir = tmp_path / "evalset"
    eval_dir.mkdir()
    (eval_dir / "sample_item.json").write_text(json.dumps({"id": "s1", "question": "qs"}))
    loaded = load_items("missing")
    assert len(loaded) == 1
    assert loaded[0]["id"] == "s1"


def test_load_items_empty(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    loaded = load_items("none")
    assert loaded == []


def test_build_result_row_missing_attrs():
    item = {"id": "x", "split": "public_dev"}
    resp = MagicMock(spec=[])  # no attrs
    row = build_result_row(item, resp, "c1", "m1", "stub", 0)
    assert row["item_id"] == "x"
    assert row["parse_status"] is None
    assert row["metrics"]["cost_usd"] == 0.0
    assert row["placeholder"] is False
