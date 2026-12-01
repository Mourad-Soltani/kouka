# Kouka Progress Log

## Current status
- **Date**: 2026-12-01 (evening run — final)
- **Sprint**: 0
- **Week / Day**: Week 1 engineer-owned items complete; founder-owned (1.6, 1.14) open. Working trees clean (public + private).
- **Gate status**: Smoke path executable. Schema validates. ADRs recorded (D1/D3/D4/D6). Lockfiles + Makefile. Validation script with rule-code histograms. Expert contracts checklist and corpus freeze plan documented. Public repo is public. Private repo (`kouka-private`) live with deterministic ingestion skeleton (SHA-256 + stratified stub + anchor_map). Week 1 gate still open: corpus-frozen tag + expert contracts remain founder-owned.

## This run (2026-12-01 evening)
- Confirmed private repo accessible and working tree clean.
- Verified `scripts/ingest_corpus.py` produces identical SHA-256 on re-run (deterministic).
- Updated both PROGRESS.md files with clear next-day instructions.
- All private paths remain denylisted from public repo. No private data committed here.

## Next steps (next run — morning or after founder action)
1. **Founder**: select concrete sources + counsel license review (1.6). Place raw documents in private location (`corpus/raw/` or via `--sources-dir`).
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
- Private ingestion skeleton confirmed deterministic.
