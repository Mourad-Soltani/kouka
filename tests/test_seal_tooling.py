"""Unit tests for seal tooling skeleton (Handoff 2.8)."""
from __future__ import annotations

import json
from pathlib import Path

import pytest

# Import from scripts (they are executable modules)
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from build_seal import build_manifest, sha256_file  # type: ignore
from verify_seal import verify_manifest  # type: ignore


def test_build_and_verify_roundtrip(tmp_path: Path):
    f1 = tmp_path / "a.txt"
    f1.write_text("hello")
    f2 = tmp_path / "b.txt"
    f2.write_text("world")
    man = build_manifest([f1, f2])
    assert man["n_files"] == 2
    assert man["files"][str(f1)] == sha256_file(f1)
    ok, msgs = verify_manifest(man)
    assert ok
    assert any("ok:" in m for m in msgs)


def test_verify_detects_tamper(tmp_path: Path):
    f = tmp_path / "a.txt"
    f.write_text("original")
    man = build_manifest([f])
    f.write_text("tampered")
    ok, msgs = verify_manifest(man)
    assert not ok
    assert any("mismatch" in m for m in msgs)


def test_verify_missing_file(tmp_path: Path):
    f = tmp_path / "gone.txt"
    f.write_text("x")
    man = build_manifest([f])
    f.unlink()
    ok, msgs = verify_manifest(man)
    assert not ok
    assert any("missing" in m for m in msgs)
