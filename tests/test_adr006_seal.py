"""ADR-006: pure verify_retriever_seal + subprocess refuse path."""
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from pathlib import Path

from harness.runner import verify_retriever_seal

ROOT = Path(__file__).resolve().parents[1]
CFG = ROOT / "docs" / "retriever_config.yaml"


def test_verify_skip_when_no_hash():
    ok, msg = verify_retriever_seal({})
    assert ok and "skip" in msg


def test_verify_refuse_mismatch():
    ok, msg = verify_retriever_seal({"retriever_config_sha256": "0" * 64}, CFG)
    assert not ok
    assert "refuse" in msg


def test_verify_ok_match():
    live = hashlib.sha256(CFG.read_bytes()).hexdigest()
    ok, msg = verify_retriever_seal({"retriever_config_sha256": live}, CFG)
    assert ok
    assert "ok" in msg


def test_subprocess_refuse_mismatch(tmp_path):
    seal = tmp_path / "SEAL_MANIFEST.json"
    seal.write_text(json.dumps({"retriever_config_sha256": "0" * 64}))
    result = subprocess.run(
        [
            sys.executable, "-m", "harness.runner",
            "--mode=final", f"--seal={seal}",
            "--evalset=placeholder", "--models=m1", "--condition=c1",
        ],
        cwd=ROOT, capture_output=True, text=True,
    )
    assert result.returncode == 2
    # Full seal verification (2.8) runs first and refuses on mismatch;
    # ADR-006 pure path is covered by unit tests above.
    assert result.returncode == 2
    assert "REFUSE" in result.stderr or "mismatch" in result.stdout


def test_subprocess_refuse_private_without_seal(tmp_path):
    """Handoff 2.8: refuse private_gold load unless final mode + verified seal."""
    result = subprocess.run(
        [
            sys.executable, "-m", "harness.runner",
            "--mode=smoke", "--evalset=private_gold", "--models=m1", "--condition=c1",
        ],
        cwd=ROOT, capture_output=True, text=True,
    )
    assert result.returncode == 2
    assert "REFUSE" in result.stderr
    assert "private" in result.stderr.lower()
