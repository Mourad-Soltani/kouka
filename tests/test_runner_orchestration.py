"""Unit tests for pure orchestration helpers in harness.runner (coverage climb)."""
from __future__ import annotations

from pathlib import Path

from harness.runner import is_full_smoke_matrix, output_dir_for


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
