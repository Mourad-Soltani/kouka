"""ADR-006: runner refuses when sealed retriever hash ≠ live config."""
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_adr006_refuse_mismatch(tmp_path):
    cfg = ROOT / "docs" / "retriever_config.yaml"
    assert cfg.exists()
    live = hashlib.sha256(cfg.read_bytes()).hexdigest()
    seal = tmp_path / "SEAL_MANIFEST.json"
    seal.write_text(json.dumps({"retriever_config_sha256": "0" * 64}))
    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "harness.runner",
            "--mode=final",
            f"--seal={seal}",
            "--evalset=placeholder",
            "--models=m1",
            "--condition=c1",
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 2
    assert "ADR-006" in result.stderr
    assert live != "0" * 64


def test_adr006_ok_when_hash_matches(tmp_path):
    cfg = ROOT / "docs" / "retriever_config.yaml"
    live = hashlib.sha256(cfg.read_bytes()).hexdigest()
    seal = tmp_path / "SEAL_MANIFEST.json"
    seal.write_text(json.dumps({"retriever_config_sha256": live}))
    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "harness.runner",
            "--mode=final",
            f"--seal={seal}",
            "--evalset=placeholder",
            "--models=m1",
            "--condition=c1",
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr
    assert "ADR-006 ok" in result.stdout
