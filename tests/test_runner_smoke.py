"""Smoke runner produces scores.json without calling providers (1.12)."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_smoke_runner():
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
    # Ensure no real provider call leaked
    assert "stub" in data.get("adapter", "")
