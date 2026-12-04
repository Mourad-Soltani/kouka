"""Unit tests for pure orchestration helpers in harness.runner (coverage climb)."""
from __future__ import annotations

from pathlib import Path
from unittest.mock import MagicMock

from harness.runner import is_full_smoke_matrix, output_dir_for, build_full_matrix_rows, build_scores_payload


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


def test_build_full_matrix_rows_with_mock():
    """Unit test pure matrix generator with mock adapters."""
    items = [{"id": "item1", "question": "q1"}, {"id": "item2", "question": "q2"}]
    mock_resp = MagicMock()
    mock_resp.parse_status = "ok"
    mock_resp.text = "stub answer"
    mock_resp.raw_sha256 = "abc"
    mock_resp.tokens_in = 10
    mock_resp.tokens_out = 5
    mock_resp.latency_ms = 100
    mock_resp.cost_usd = 0.001

    mock_adapter = MagicMock()
    mock_adapter.generate.return_value = mock_resp

    adapters = {"m1": mock_adapter}
    conditions = ["c1", "c2"]
    n_runs = 1

    rows = build_full_matrix_rows(items, adapters, conditions, n_runs)
    assert len(rows) == 4  # 2 items × 2 conditions × 1 run × 1 model
    assert all(r["model"] == "m1" for r in rows)
    assert all(r["adapter"] == "openai-stub" for r in rows)
    assert mock_adapter.generate.call_count == 4


def test_verify_retriever_seal_no_hash():
    from harness.runner import verify_retriever_seal
    ok, msg = verify_retriever_seal({})
    assert ok is True
    assert "skip" in msg


def test_verify_retriever_seal_missing_config(tmp_path):
    from harness.runner import verify_retriever_seal
    seal = {"retriever_config_sha256": "deadbeef"}
    ok, msg = verify_retriever_seal(seal, config_path=tmp_path / "missing.yaml")
    assert ok is False
    assert "requires" in msg


def test_verify_retriever_seal_mismatch(tmp_path):
    from harness.runner import verify_retriever_seal
    import hashlib
    cfg = tmp_path / "retriever_config.yaml"
    cfg.write_text("dummy: true\n")
    live = hashlib.sha256(cfg.read_bytes()).hexdigest()
    seal = {"retriever_config_sha256": "wronghash"}
    ok, msg = verify_retriever_seal(seal, config_path=cfg)
    assert ok is False
    assert live in msg or "refuse" in msg


def test_verify_retriever_seal_ok(tmp_path):
    from harness.runner import verify_retriever_seal
    import hashlib
    cfg = tmp_path / "retriever_config.yaml"
    cfg.write_text("dummy: true\n")
    live = hashlib.sha256(cfg.read_bytes()).hexdigest()
    seal = {"retriever_config_sha256": live}
    ok, msg = verify_retriever_seal(seal, config_path=cfg)
    assert ok is True
    assert live in msg
