# Kouka Progress Log

## Current status
- **Date**: 2026-11-30 (evening run)
- **Sprint**: 0
- **Week / Day**: Week 1 Day 3 (schema, interfaces, smoke test) — 1.10 completed
- **Gate status**: Smoke path executable via real adapter interface (stub). Schema validates. ADRs for D1/D3/D4 recorded (defaults). 1.10 source-of-truth + CI drift check in place. Week 1 gate still open: corpus-frozen tag + expert contracts remain founder-owned.

## This run (2026-11-30 evening)
- Added scripts/generate_methodology.py: generates METHODOLOGY.md and canonical module docstrings from docs/metrics.yaml (ENGINEERING_HANDOFF.md §3.4 / 1.10).
- Generated METHODOLOGY.md and updated harness/metrics/*.py docstrings to match the yaml exactly.
- Added scripts/check_methodology_drift.py + .github/workflows/methodology-drift.yml so CI fails if generated artifacts drift.
- Acceptance 1.10: CI diff check passes; metrics cannot drift from docs/metrics.yaml.

## Next steps (Day 4+)
1. Pin env-eval / env-train lockfiles (1.4) — currently only pyproject.toml. Create requirements-eval.lock / requirements-train.lock or uv/poetry equivalents and verify make test.
2. Complete PLAN.md with verbatim Rule 1 / Rule 2 text (1.2) once founder confirms companion text.
3. Founder: select concrete sources + counsel license review (1.6), then ingestion tooling (1.7-1.8) → `corpus-frozen` tag.
4. Founder: expert contracts + rubric delivery (1.14).
5. Only after Week 1 gate (a+b+c): begin Weeks 2-3 gold-set work. Engineer validates IDs/codes only; never reads private_gold text.

## Blockers
- Corpus licensing and expert contracts are founder-owned (1.6, 1.14).
- No private data committed to public repo (denylist + gitignore + CI enforce).

## Gate notes
- G1–G8, freeze F1–F9, Go/No-Go, training isolation, one-shot sealed run: not yet applicable (Week 1).
- Private paths remain exclusively in kouka-private.
- 1.10 and 1.12 acceptance paths now demonstrable.
