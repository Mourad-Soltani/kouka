# Kouka Progress Log

## Current status
- **Date**: 2026-12-06 (evening)
- **Sprint**: 0
- **Week / Day**: Week 2 — 2.2 hash skeleton landed; founder path open
- **Gate status**: Week 1 founder gate CLOSED. Placeholder + five-item public sample validation green. Real five-item sample pending founder authorship (F4). No gold items authored by engineer.

## Small-commit boundary (binding from 2026-12-06)
- **Direct to main** (after `make test` / local pytest green): `harness/`, `tests/`, `scripts/`, `docs/` (non-metrics), `SECURITY.md`, `PROGRESS.md`.
- **Branch + PR required**: `reliability-core/`, `docs/metrics.yaml`, `evalset/schema.json`, `scorecard/PREREGISTRATION.md`, `PLAN.md`, any ADR, any file delete, dependency declaration changes, anything in `kouka-private`.
- **Exception closed**: commit `dc9e8a0` classified as **advance (stub → RRF)**, not modification of a frozen surface. **From the next reliability-core change: branch + PR, no exceptions.**

## This evening run (2026-12-06 evening)
- Finished partial 2.2 work: added `compute_retriever_config_hash()` to `reliability-core/retrieval.py` (hashes public stub `docs/retriever_config.yaml`). Deterministic.
- Added unit test `test_retriever_config_hash_stable` in `tests/test_retrieval.py`.
- Branch `evening-dec6-hash-and-progress` created for PR (reliability-core change).
- Working trees clean on both repos. No private data touched. Denylist intact.
- Private PROGRESS already in sync from morning.

## Founder actions still open
- **F3**: Cure second expert contract or confirm slip (b) remains (Week 2 ends Dec 18 if uncured).
- **F4**: Author 5 real gold items against accepted rubric (Monday EOD sequence).
- **F2**: Sign P1–P4 on PR #9 (Wednesday).

## Next steps (Monday morning pickup)
1. Merge or review PR for 2.2 hash (this branch) after CI green.
2. Engineer: begin 2.5 adapters (anthropic already present; local Qwen / judge stubs) on public only — branch+PR if touching reliability-core.
3. Founder: F4 five real items; engineer validates with `scripts/validate_evalset.py` (IDs/codes only).
4. Close or rebase open PR #10 (superseded by this evening work + morning RRF).
5. Continue seal tooling skeleton (2.8) in private if founder authorizes write.

## Blockers
- F3 second expert contract (or confirmed slip).
- Real five-item sample not yet authored (founder F4).
- Open PR #9 (P1–P4) awaiting founder signature.
- GitHub connected tools limited scope (403 on some issue writes); used direct git for commits.

## Gate notes
- Denylist enforced. Training isolation intact. Fusion = weighted RRF (ADR-007). Hash skeleton in place.
- Dual repos exist; private corpus-frozen tagged on starter public-domain set.
- No gold-set items beyond placeholders/public samples until founder authors real ones and validation green.
