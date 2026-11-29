# Kouka Progress Log

## Current status
- **Date**: 2026-11-29 (evening run)
- **Sprint**: 0
- **Week / Day**: Week 1 Day 1-2 (scaffold, governance, defaults recorded)
- **Gate status**: Smoke path executable. Schema validates. ADRs for D1/D3/D4 recorded (defaults). Week 1 gate still open: corpus-frozen tag + expert contracts remain founder-owned.

## This run (evening — finish partial + clean)
- Recorded ADR-001 (D1 Rule 1(b) default), ADR-002 (D3 corpus sources default), ADR-003 (D4 gold-set method default).
- Added `docs/metrics.yaml` as source of truth for the seven metrics (§3.4) + `scripts/generate_metrics.py` stub for 1.10 drift check.
- Added `.githooks/pre-commit` denylist for private path patterns (1.3).
- Added `.github/workflows/denylist.yml` CI check that fails on private paths in the public repo.
- Updated PROGRESS.md with clear next-day instructions.

## Next steps (morning of next run / Day 3+)
1. Enable the pre-commit hook locally: `git config core.hooksPath .githooks` (or document in README).
2. Implement minimal openai adapter (stub or real behind env key) so 1.12 acceptance can be demonstrated beyond the current smoke path.
3. Add a CI step that runs `scripts/generate_metrics.py` and diffs against committed METHODOLOGY.md once generated.
4. Founder: select concrete sources + counsel license review (1.6), then ingestion tooling (1.7-1.8) → `corpus-frozen` tag.
5. Founder: expert contracts + rubric delivery (1.14).
6. Only after Week 1 gate (a+b+c): begin Weeks 2-3 gold-set work. Engineer validates IDs/codes only; never reads private_gold text.

## Blockers
- Corpus licensing and expert contracts are founder-owned (1.6, 1.14).
- No private data committed to public repo (denylist + gitignore + CI now enforce).

## Gate notes
- G1–G8, freeze F1–F9, Go/No-Go, training isolation, one-shot sealed run: not yet applicable (Week 1).
- Private paths remain exclusively in kouka-private.
