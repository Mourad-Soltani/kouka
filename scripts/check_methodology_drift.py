#!/usr/bin/env python3
"""CI check: regenerate METHODOLOGY.md + docstrings and fail if they differ from committed.

Satisfies ENGINEERING_HANDOFF.md 1.10 acceptance: CI diff check passes; they cannot drift.
"""
from __future__ import annotations

import subprocess
import sys
import tempfile
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]


def main() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = pathlib.Path(tmp)
        # Copy current state
        subprocess.run(["cp", "-r", str(ROOT / "docs"), str(ROOT / "harness"), str(ROOT / "METHODOLOGY.md"), str(tmp_path)], check=True)
        # Run generator in place (it overwrites)
        result = subprocess.run([sys.executable, str(ROOT / "scripts" / "generate_methodology.py")], cwd=ROOT, capture_output=True, text=True)
        if result.returncode != 0:
            print(result.stderr)
            return 1
        # Diff
        diff = subprocess.run(["git", "diff", "--exit-code", "METHODOLOGY.md", "harness/metrics/"], cwd=ROOT, capture_output=True, text=True)
        if diff.returncode != 0:
            print("DRIFT DETECTED: generated methodology/docstrings differ from committed versions.")
            print(diff.stdout)
            print("Run: python scripts/generate_methodology.py && git add METHODOLOGY.md harness/metrics/")
            return 1
    print("No methodology drift.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
