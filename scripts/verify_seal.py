#!/usr/bin/env python3
"""verify_seal.py — Handoff 2.8 skeleton.

Verifies every file listed in SEAL_MANIFEST.json still matches its recorded SHA-256.
Returns non-zero if any mismatch (runner must refuse --mode=final).

Usage:
  python scripts/verify_seal.py SEAL_MANIFEST.json
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def verify_manifest(manifest: dict) -> tuple[bool, list[str]]:
    """Return (ok, messages). Pure enough for unit tests."""
    msgs: list[str] = []
    files = manifest.get("files") or {}
    ok = True
    for rel, expected in files.items():
        p = Path(rel)
        if not p.is_file():
            ok = False
            msgs.append(f"missing: {rel}")
            continue
        live = sha256_file(p)
        if live != expected:
            ok = False
            msgs.append(f"mismatch: {rel} live={live} expected={expected}")
        else:
            msgs.append(f"ok: {rel}")
    # ADR-006 retriever config if present
    sealed_rc = manifest.get("retriever_config_sha256")
    if sealed_rc:
        rc = Path("docs/retriever_config.yaml")
        if not rc.is_file():
            ok = False
            msgs.append("missing retriever_config.yaml required by seal")
        else:
            live = sha256_file(rc)
            if live != sealed_rc:
                ok = False
                msgs.append(f"retriever mismatch live={live} sealed={sealed_rc}")
            else:
                msgs.append(f"ok: retriever_config_sha256={live}")
    return ok, msgs


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify SEAL_MANIFEST.json (Handoff 2.8)")
    parser.add_argument("manifest", help="Path to SEAL_MANIFEST.json")
    args = parser.parse_args()

    path = Path(args.manifest)
    if not path.is_file():
        print(f"[verify_seal] not found: {path}", file=sys.stderr)
        return 2
    manifest = json.loads(path.read_text())
    ok, msgs = verify_manifest(manifest)
    for m in msgs:
        print(f"[verify_seal] {m}")
    if not ok:
        print("[verify_seal] REFUSE: seal verification failed", file=sys.stderr)
        return 2
    print("[verify_seal] OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
