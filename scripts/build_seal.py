#!/usr/bin/env python3
"""build_seal.py — Handoff 2.8 skeleton.

Produces a SEAL_MANIFEST.json containing SHA-256 of every listed file.
Private artifacts are never included in the public repo; this tool is
for the public-side freeze surface (prompts, config, code, etc.).

Usage:
  python scripts/build_seal.py --out SEAL_MANIFEST.json --paths docs/retriever_config.yaml harness/runner.py
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Iterable


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def build_manifest(paths: Iterable[Path], extra: dict | None = None) -> dict:
    files: dict[str, str] = {}
    for p in paths:
        p = Path(p)
        if not p.is_file():
            raise FileNotFoundError(f"not a file: {p}")
        files[str(p)] = sha256_file(p)
    manifest = {
        "version": "0.1-skeleton",
        "files": files,
        "n_files": len(files),
    }
    if extra:
        manifest.update(extra)
    return manifest


def main() -> int:
    parser = argparse.ArgumentParser(description="Build SEAL_MANIFEST.json (Handoff 2.8)")
    parser.add_argument("--out", default="SEAL_MANIFEST.json")
    parser.add_argument("--paths", nargs="+", required=True, help="Files to seal")
    parser.add_argument("--retriever-config", default=None, help="Optional path whose hash is stored as retriever_config_sha256")
    args = parser.parse_args()

    paths = [Path(p) for p in args.paths]
    extra = {}
    if args.retriever_config:
        rc = Path(args.retriever_config)
        extra["retriever_config_sha256"] = sha256_file(rc)
    manifest = build_manifest(paths, extra)
    Path(args.out).write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n")
    print(f"[build_seal] wrote {args.out} ({manifest['n_files']} files)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
