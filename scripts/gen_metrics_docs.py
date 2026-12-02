#!/usr/bin/env python3
"""Generate METHODOLOGY.md and metric docstrings from docs/metrics.yaml.

Idempotent. CI (methodology-drift.yml) fails if committed docs drift from yaml.
Wrapper around generate_methodology.py for the E2 naming in Week 1 close-out memo.
"""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent
script = ROOT / "scripts" / "generate_methodology.py"
rc = subprocess.call([sys.executable, str(script)])
if rc != 0:
    sys.exit(rc)
# Also ensure scorecard/repro has a symlink or copy of METHODOLOGY for repro package
repro = ROOT / "scorecard" / "repro"
repro.mkdir(parents=True, exist_ok=True)
src = ROOT / "METHODOLOGY.md"
dst = repro / "METHODOLOGY.md"
if src.exists():
    dst.write_text(src.read_text())
    print(f"Copied METHODOLOGY.md → {dst}")
print("gen_metrics_docs: OK")
