"""Unit tests for pure helper functions in harness.runner (coverage climb)."""
from pathlib import Path

from harness.runner import (
    is_full_smoke_matrix,
    output_dir_for,
    build_scores_payload,
)


def test_is_full_smoke_matrix():
    assert is_full_smoke_matrix("smoke", "all", "all") is True
    assert is_full_smoke_matrix("smoke", "m1", "all") is False
    assert is_full_smoke_matrix("baseline", "all", "all") is False


def test_output_dir_for():
    assert output_dir_for("placeholder", "smoke", "m1") == Path("baselines/results/smoke")
    assert output_dir_for("public_dev", "baseline", "m1") == Path("baselines/results/m1")
    assert output_dir_for("public_dev", "baseline", "all") == Path("baselines/results/matrix")


def test_build_scores_payload_full():
    payload = build_scores_payload(
        mode="smoke",
        evalset="placeholder",
        models_label="m1,m2",
        condition_label="c1,c2",
        n_items=3,
        rows=[{}, {}],
        adapter_label="matrix-stub",
        is_full_matrix=True,
    )
    assert payload["n_rows"] == 2
    assert payload["full_matrix"] is True
    assert "B1 full smoke matrix" in payload["note"]


def test_build_scores_payload_legacy():
    payload = build_scores_payload(
        mode="smoke",
        evalset="placeholder",
        models_label="m1",
        condition_label="c2",
        n_items=1,
        rows=[{}],
        adapter_label="openai-stub",
        is_full_matrix=False,
    )
    assert payload["full_matrix"] is False
    assert "Week 1 smoke path" in payload["note"]
