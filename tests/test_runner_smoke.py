"""Smoke runner produces scores.json without calling providers (1.12 + B1/B4)."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_smoke_runner_single():
    """Legacy 1.12 acceptance: single model/condition."""
    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "harness.runner",
            "--evalset=placeholder",
            "--models=m1",
            "--condition=c2",
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr
    scores_path = ROOT / "baselines" / "results" / "smoke" / "scores.json"
    assert scores_path.exists(), f"missing {scores_path}"
    data = json.loads(scores_path.read_text())
    assert data["status"] == "smoke"
    assert data["n_items"] >= 3
    assert data["n_rows"] >= 3
    assert data["condition"] == "c2"
    assert data["adapter"] == "openai-stub"
    assert data.get("full_matrix") is False
    # Ensure no real provider call leaked
    assert "stub" in data.get("adapter", "")


def test_smoke_runner_full_matrix():
    """B1/B4: 3 items × 2 adapters × 2 conditions × 2 runs = 24 rows."""
    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "harness.runner",
            "--mode=smoke",
            "--evalset=placeholder",
            "--models=all",
            "--condition=all",
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr + result.stdout
    scores_path = ROOT / "baselines" / "results" / "smoke" / "scores.json"
    assert scores_path.exists()
    data = json.loads(scores_path.read_text())
    assert data["status"] == "smoke"
    assert data["n_items"] == 3
    assert data["n_rows"] == 24, f"expected 24 rows, got {data['n_rows']}"
    assert data["full_matrix"] is True
    assert data["models"] == "m1,m2"
    assert data["condition"] == "c1,c2"
    assert data["adapter"] == "matrix-stub"

    # Coverage checks
    models = {r["model"] for r in data["rows"]}
    conditions = {r["condition"] for r in data["rows"]}
    run_indices = {r["run_index"] for r in data["rows"]}
    item_ids = {r["item_id"] for r in data["rows"]}
    assert models == {"m1", "m2"}
    assert conditions == {"c1", "c2"}
    assert run_indices == {0, 1}
    assert len(item_ids) == 3
    # Every combination appears
    combos = {(r["model"], r["condition"], r["run_index"], r["item_id"]) for r in data["rows"]}
    assert len(combos) == 24
