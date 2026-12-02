#!/usr/bin/env python3
"""Alias for generate_methodology.py (kept so older memo/issue text still works).

Canonical writer is scripts/generate_methodology.py — it also copies METHODOLOGY.md
into scorecard/repro/. Do not put logic here; it will reintroduce drift.
"""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent
rc = subprocess.call([sys.executable, str(ROOT / "scripts" / "generate_methodology.py")])
sys.exit(rc)
