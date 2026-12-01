# Kouka Progress Log

## Current status
- **Date**: 2026-12-01 (evening run)
- **Sprint**: 0
- **Week / Day**: Week 1 engineer-owned items complete; founder-owned (1.6, 1.14) open. Working tree clean.
- **Gate status**: Smoke path executable. Schema validates. ADRs recorded (D1/D3/D4/D6). Lockfiles + Makefile. Validation script with rule-code histograms. Expert contracts checklist and corpus freeze plan documented. Public repo is public. Private ingestion skeleton enhanced (SHA-256 + basic manifest). Week 1 gate still open: corpus-frozen tag + expert contracts remain founder-owned.

## This run (2026-12-01 evening)
- Confirmed unit tests pass (5/5 after deps).
- Enhanced private `scripts/ingest_corpus.py` to compute deterministic SHA-256 and emit provisional `corpus_manifest.json`.
- Added PROGRESS.md to kouka-private.
- Updated this PROGRESS.md with clear next-day instructions.
- All private paths remain denylisted from public repo. No private data committed here.

## Next steps (next run — morning or after founder action)
1. **Founder**: select concrete sources + counsel license review (1.6). Place raw documents in private location.
2. **Founder**: complete expert contracts + rubric delivery (1.14) per docs/EXPERT_CONTRACTS_CHECKLIST.md.
3. Engineer (once sources exist): run/extend ingestion in kouka-private → full corpus_manifest.json + anchor_map.json → tag `corpus-frozen`.
4. Complete PLAN.md with verbatim Rule 1 / Rule 2 text (1.2) once founder confirms companion text (or apply D1 default more fully).
5. Engineer: once corpus_manifest and anchor_map exist (private), extend validate_evalset.py with citation resolution and near-duplicate flags (still ID/code only).
6. Only after Week 1 gate (a+b+c): begin Weeks 2-3 gold-set work. Engineer validates IDs/codes only; never reads private_gold text.

## Blockers
- Corpus licensing and expert contracts are founder-owned (1.6, 1.14).
- No private data committed to public repo (denylist + gitignore + CI enforce).

## Gate notes
- G1–G8, freeze F1–F9, Go/No-Go, training isolation, one-shot sealed run: not yet applicable (Week 1).
- Private paths remain exclusively in kouka-private.
- 1.4, 1.5, 1.9, 1.10, 1.12, 1.13 acceptance paths demonstrable.
- Validation script produces rule-code histograms for Week 2 daily checks.
- D6 default recorded. D1/D3/D4 defaults recorded as ADRs.
