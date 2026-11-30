# Kouka Progress Log

## Current status
- **Date**: 2026-11-30 (evening run)
- **Sprint**: 0
- **Week / Day**: Week 1 Day 4 (lockfiles) — 1.4 completed
- **Gate status**: Smoke path executable. Schema validates. ADRs recorded. 1.10 source-of-truth + CI. Lockfiles for env-eval / env-train generated and Makefile targets added. Week 1 gate still open: corpus-frozen tag + expert contracts remain founder-owned.

## This run (2026-11-30 evening)
- Created requirements-eval.in / requirements-train.in separating harness/metrics/providers from vllm/train deps (ENGINEERING_HANDOFF.md §1.4).
- Generated requirements-eval.lock and requirements-train.lock via `uv pip compile` (Python 3.11).
- Updated Makefile with setup-eval / setup-train targets that install from lockfiles.
- Acceptance 1.4: both environments install from lockfile; `make test` remains green (verified locally).

## Next steps (Day 5+)
1. Founder: select concrete sources + counsel license review (1.6), then ingestion tooling (1.7-1.8) → `corpus-frozen` tag.
2. Founder: expert contracts + rubric delivery (1.14).
3. Complete PLAN.md with verbatim Rule 1 / Rule 2 text (1.2) once founder confirms companion text.
4. Only after Week 1 gate (a+b+c): begin Weeks 2-3 gold-set work. Engineer validates IDs/codes only; never reads private_gold text.

## Blockers
- Corpus licensing and expert contracts are founder-owned (1.6, 1.14).
- No private data committed to public repo (denylist + gitignore + CI enforce).

## Gate notes
- G1–G8, freeze F1–F9, Go/No-Go, training isolation, one-shot sealed run: not yet applicable (Week 1).
- Private paths remain exclusively in kouka-private.
- 1.4, 1.10 and 1.12 acceptance paths now demonstrable.
