"""Unit tests for pure orchestration helpers in harness.runner (coverage climb)."""
from __future__ import annotations

from pathlib import Path

from harness.runner import is_full_smoke_matrix, output_dir_for, build_scores_payload


def test_is_full_smoke_matrix_true():
    assert is_full_smoke_matrix("smoke", "all", "all") is True


def test_is_full_smoke_matrix_false_cases():
    assert is_full_smoke_matrix("smoke", "m1", "all") is False
    assert is_full_smoke_matrix("smoke", "all", "c1") is False
    assert is_full_smoke_matrix("baseline", "all", "all") is False
    assert is_full_smoke_matrix("smoke", "all", "c2") is False


def test_output_dir_for_smoke_and_placeholder():
    assert output_dir_for("placeholder", "smoke", "m1") == Path("baselines/results/smoke")
    assert output_dir_for("public_dev", "smoke", "all") == Path("baselines/results/smoke")


def test_output_dir_for_other():
    assert output_dir_for("public_dev", "baseline", "m1") == Path("baselines/results/m1")
    assert output_dir_for("public_dev", "baseline", "all") == Path("baselines/results/matrix")


def test_build_scores_payload_smoke_matrix():
    rows = [{"item_id": "1"}]
    payload = build_scores_payload(
        mode="smoke",
        evalset="placeholder",
        models_label="m1,m2",
        condition_label="c1,c2",
        n_items=3,
        rows=rows,
        adapter_label="matrix-stub",
        is_full_matrix=True,
    )
    assert payload["status"] == "smoke"
    assert payload["n_rows"] == 1
    assert payload["full_matrix"] is True
    assert "B1 full smoke matrix" in payload["note"]
    assert payload["rows"] is rows


def test_build_scores_payload_single_path():
    payload = build_scores_payload(
        mode="smoke",
        evalset="placeholder",
        models_label="m1",
        condition_label="c2",
        n_items=1,
        rows=[],
        adapter_label="openai-stub",
        is_full_matrix=False,
    )
    assert payload["full_matrix"] is False
    assert "Week 1 smoke path" in payload["note"]
    assert payload["n_rows"] == 0


def test_interleaved_order_deterministic():
    from harness.runner import interleaved_order
    order1 = interleaved_order(["c1", "c2"], ["i1", "i2"], 2, seed=42)
    order2 = interleaved_order(["c1", "c2"], ["i1", "i2"], 2, seed=42)
    assert order1 == order2
    assert len(order1) == 8
    assert all(isinstance(t, tuple) and len(t) == 3 for t in order1)
