"""Smoke runner produces scores.json without calling providers."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_smoke_runner():
    result = subprocess.run(
        [sys.executable, "-m", "harness.runner", "--evalset=placeholder", "--models=m1", "--condition=c1"],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr
    scores_path = ROOT / "baselines" / "results" / "m1" / "scores.json"
    assert scores_path.exists()
    data = json.loads(scores_path.read_text())
    assert data["status"] == "smoke"
    assert data["n_items"] >= 1
    assert data["n_rows"] >= 1
