# Kouka Progress Log

## Current status
- **Date**: 2026-12-01
- **Sprint**: 0
- **Week / Day**: Week 1 Day 5 in progress (expanding validation tooling).
- **Gate status**: Smoke path executable. Schema validates. ADRs recorded. 1.10 source-of-truth + CI. Lockfiles for env-eval / env-train generated and Makefile targets added. Validation script expanded with rule-code histograms. Week 1 gate still open: corpus-frozen tag + expert contracts remain founder-owned.

## This run (2026-12-01)
- Expanded scripts/validate_evalset.py to emit rule-code histograms and additional structural checks (citation subset, answerable/unanswerable consistency, difficulty/gold presence).
- Checks remain ID/code only; no answer text or private_gold content is read or logged beyond IDs.
- Script reports per-item violations by code and a sorted histogram at the end.
- Acceptance path: python scripts/validate_evalset.py (on placeholder/sample items) produces histogram including OK and any rule codes.

## Next steps (Day 5 / next run)
1. Founder: select concrete sources + counsel license review (1.6), then ingestion tooling (1.7-1.8) → `corpus-frozen` tag.
2. Founder: expert contracts + rubric delivery (1.14).
3. Complete PLAN.md with verbatim Rule 1 / Rule 2 text (1.2) once founder confirms companion text.
4. Engineer: once corpus_manifest and anchor_map exist (private), extend validate_evalset.py with citation resolution and near-duplicate flags (still ID/code only).
5. Only after Week 1 gate (a+b+c): begin Weeks 2-3 gold-set work. Engineer validates IDs/codes only; never reads private_gold text.

## Blockers
- Corpus licensing and expert contracts are founder-owned (1.6, 1.14).
- No private data committed to public repo (denylist + gitignore + CI enforce).

## Gate notes
- G1–G8, freeze F1–F9, Go/No-Go, training isolation, one-shot sealed run: not yet applicable (Week 1).
- Private paths remain exclusively in kouka-private.
- 1.4, 1.9, 1.10 and 1.12 acceptance paths now demonstrable.
- Validation script now produces rule-code histograms for Week 2 daily checks.
