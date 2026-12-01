# Kouka Progress Log

## Current status
- **Date**: 2026-12-01
- **Sprint**: 0
- **Week / Day**: Week 1 engineer-owned items complete; founder-owned (1.6, 1.14) open.
- **Gate status**: Smoke path executable. Schema validates. ADRs recorded (D1/D3/D4/D6). Lockfiles + Makefile. Validation script with rule-code histograms. Expert contracts checklist and corpus freeze plan documented. Public repo is now public. Corpus ingestion skeleton added in private. Week 1 gate still open: corpus-frozen tag + expert contracts remain founder-owned.

## This run (2026-12-01 agent)
- Made public repo `kouka` actually public (was private).
- Added `scripts/ingest_corpus.py` skeleton in `kouka-private` (ready for 1.7 once sources confirmed).
- Confirmed smoke test and unit tests pass locally.
- Updated PROGRESS.md.
- All private paths remain denylisted from public repo.

## Next steps (post-Week 1 / next run)
1. Founder: select concrete sources + counsel license review (1.6), then run/extend ingestion tooling (1.7-1.8) → `corpus-frozen` tag on private repo.
2. Founder: complete expert contracts + rubric delivery (1.14) per checklist.
3. Complete PLAN.md with verbatim Rule 1 / Rule 2 text (1.2) once founder confirms companion text.
4. Engineer: once corpus_manifest and anchor_map exist (private), extend validate_evalset.py with citation resolution and near-duplicate flags (still ID/code only).
5. Only after Week 1 gate (a+b+c): begin Weeks 2-3 gold-set work. Engineer validates IDs/codes only; never reads private_gold text.

## Blockers
- Corpus licensing and expert contracts are founder-owned (1.6, 1.14).
- No private data committed to public repo (denylist + gitignore + CI enforce).

## Gate notes
- G1–G8, freeze F1–F9, Go/No-Go, training isolation, one-shot sealed run: not yet applicable (Week 1).
- Private paths remain exclusively in kouka-private.
- 1.4, 1.5, 1.9, 1.10, 1.12, 1.13 acceptance paths now demonstrable.
- Validation script now produces rule-code histograms for Week 2 daily checks.
- D6 default recorded.
