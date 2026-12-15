"""Unit tests for compute_agreement.py (IDs/metrics only)."""
import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "compute_agreement.py"


def write_jsonl(path: Path, rows):
    path.write_text("\n".join(json.dumps(r) for r in rows) + "\n")


def test_perfect_agreement(tmp_path):
    a = tmp_path / "a.jsonl"
    b = tmp_path / "b.jsonl"
    write_jsonl(a, [{"id": "1", "answer": "yes"}, {"id": "2", "answer": "no"}])
    write_jsonl(b, [{"id": "1", "answer": "yes"}, {"id": "2", "answer": "no"}])
    result = subprocess.run(
        [sys.executable, str(SCRIPT), "--a", str(a), "--b", str(b)],
        capture_output=True, text=True, check=True,
    )
    report = json.loads(result.stdout)
    assert report["n_overlapping"] == 2
    assert report["kappa"] == 1.0


def test_no_overlap(tmp_path):
    a = tmp_path / "a.jsonl"
    b = tmp_path / "b.jsonl"
    write_jsonl(a, [{"id": "1", "answer": "yes"}])
    write_jsonl(b, [{"id": "2", "answer": "no"}])
    result = subprocess.run(
        [sys.executable, str(SCRIPT), "--a", str(a), "--b", str(b)],
        capture_output=True, text=True, check=True,
    )
    report = json.loads(result.stdout)
    assert report["n_overlapping"] == 0
    assert report["kappa"] == 0.0
