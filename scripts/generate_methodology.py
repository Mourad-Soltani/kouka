#!/usr/bin/env python3
"""Generate METHODOLOGY.md and metric module docstrings from docs/metrics.yaml.

This is the single source of truth (ENGINEERING_HANDOFF.md §3.4 / 1.10).
CI must fail if generated artifacts drift.
"""
from __future__ import annotations

import pathlib
import textwrap
import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
YAML_PATH = ROOT / "docs" / "metrics.yaml"
METHODOLOGY = ROOT / "METHODOLOGY.md"
METRICS_DIR = ROOT / "harness" / "metrics"


def load() -> dict:
    with YAML_PATH.open() as f:
        return yaml.safe_load(f)


def generate_methodology(data: dict) -> str:
    lines = [
        "# Kouka Methodology",
        "",
        "Generated from `docs/metrics.yaml` (do not edit by hand).",
        "Source of truth for ENGINEERING_HANDOFF.md §3.4.",
        "",
        f"Version: {data.get('version', '1.0')}",
        "",
        "## Metrics",
        "",
    ]
    for m in data["metrics"]:
        lines.append(f"### {m['name']} (`{m['id']}`)")
        lines.append("")
        lines.append(f"- **Scope**: {m['scope']}")
        lines.append(f"- **Definition**: {m['description']}")
        lines.append("")
    lines.append("## Row scoring")
    lines.append("")
    lines.append(data.get("row_scoring", "").strip())
    lines.append("")
    return "\n".join(lines)


def update_docstring(path: pathlib.Path, metric: dict) -> None:
    """Replace or insert the leading module docstring with the canonical one."""
    text = path.read_text()
    canonical = (
        f'"""{metric["name"]} metric — ENGINEERING_HANDOFF.md §3.4.\n'
        f"\n"
        f"{metric['description']}\n"
        f'"""\n'
    )
    if text.startswith('"""'):
        # Replace existing docstring
        end = text.find('"""', 3)
        if end != -1:
            rest = text[end + 3 :].lstrip("\n")
            path.write_text(canonical + rest)
            return
    # Prepend if none
    path.write_text(canonical + text)


def main() -> None:
    data = load()
    METHODOLOGY.write_text(generate_methodology(data))
    id_to_metric = {m["id"]: m for m in data["metrics"]}
    for py in METRICS_DIR.glob("*.py"):
        if py.name == "__init__.py":
            continue
        mid = py.stem
        if mid in id_to_metric:
            update_docstring(py, id_to_metric[mid])
    # Repro package must ship the same METHODOLOGY.md the drift checker validates.
    # Kept in the writer (not a separate wrapper) so one path cannot diverge (ADR risk).
    repro = ROOT / "scorecard" / "repro"
    repro.mkdir(parents=True, exist_ok=True)
    (repro / "METHODOLOGY.md").write_text(METHODOLOGY.read_text())
    print(f"Generated {METHODOLOGY.relative_to(ROOT)}, updated metric docstrings, copied to scorecard/repro/")


if __name__ == "__main__":
    main()
