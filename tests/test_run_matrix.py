"""Unit tests for run_matrix pure orchestration (coverage climb)."""
from __future__ import annotations

from types import SimpleNamespace

from harness.runner import run_matrix


def _stub_generate(adapter, question: str, passages: list[str]):
    return SimpleNamespace(
        text="stub",
        parse_status="ok",
        raw_sha256="abc",
        tokens_in=1,
        tokens_out=1,
        latency_ms=1.0,
        cost_usd=0.0,
    )


def test_run_matrix_full_row_count_and_keys():
    items = [
        {"id": "i1", "question": "q1", "split": "public_dev"},
        {"id": "i2", "question": "q2", "split": "public_dev"},
        {"id": "i3", "question": "q3", "split": "public_dev"},
    ]
    # 3 items x 2 models x 2 conditions x 2 runs = 24
    rows, adapter_label, models_label, condition_label = run_matrix(
        items,
        is_full_matrix=True,
        condition="all",
        models="all",
        use_stub=True,
        n_runs=2,
        generate_fn=_stub_generate,
    )
    assert len(rows) == 24
    assert adapter_label == "matrix-stub"
    assert models_label == "m1,m2"
    assert condition_label == "c1,c2"
    # every row carries the required identity tuple
    seen = {(r["item_id"], r["model"], r["condition"], r["run_index"]) for r in rows}
    assert len(seen) == 24
    assert ("i1", "m1", "c1", 0) in seen
    assert ("i3", "m2", "c2", 1) in seen


def test_run_matrix_single_path_row_count():
    items = [{"id": "only", "question": "q", "split": "public_dev"}]
    rows, adapter_label, models_label, condition_label = run_matrix(
        items,
        is_full_matrix=False,
        condition="c2",
        models="m1",
        use_stub=True,
        n_runs=2,
        generate_fn=_stub_generate,
    )
    assert len(rows) == 2
    assert models_label == "m1"
    assert condition_label == "c2"
    assert all(r["item_id"] == "only" for r in rows)
    assert {r["run_index"] for r in rows} == {0, 1}
