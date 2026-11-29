#!/usr/bin/env python3
"""Generate metric docstrings and METHODOLOGY.md from docs/metrics.yaml.
Run in CI to enforce no drift (step 1.10).
"""
import yaml
from pathlib import Path

def main():
    with open("docs/metrics.yaml") as f:
        data = yaml.safe_load(f)
    print("# METHODOLOGY.md (generated — do not edit)")
    print()
    for m in data["metrics"]:
        print(f"## {m['name']}")
        print(m["description"])
        print()
    print("## Row scoring")
    print(data["row_scoring"])

if __name__ == "__main__":
    main()
