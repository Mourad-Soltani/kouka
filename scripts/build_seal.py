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

# Default public freeze surface (Handoff 2.8 / Week 2). Private paths excluded by construction.
DEFAULT_PUBLIC_PATHS = [
    "docs/retriever_config.yaml",
    "evalset/schema.json",
    "harness/runner.py",
    "harness/parse.py",
    "harness/adapters/base.py",
    "harness/adapters/openai_adapter.py",
    "harness/adapters/anthropic_adapter.py",
    "harness/adapters/local_qwen_adapter.py",
    "harness/adapters/judge_adapter.py",
    "scripts/validate_evalset.py",
    "scripts/build_seal.py",
    "scripts/verify_seal.py",
    "reliability-core/retrieval.py",
]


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
    parser.add_argument("--paths", nargs="*", help="Files to seal (optional if --public-default)")
    parser.add_argument("--public-default", action="store_true", help="Include the default public freeze surface")
    parser.add_argument("--retriever-config", default=None, help="Optional path whose hash is stored as retriever_config_sha256")
    args = parser.parse_args()

    paths: list[Path] = [Path(p) for p in (args.paths or [])]
    if args.public_default:
        for rel in DEFAULT_PUBLIC_PATHS:
            rp = Path(rel)
            if rp.is_file():
                paths.append(rp)
    if not paths:
        parser.error("no paths given and --public-default produced none")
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
