# Kouka Progress Log

## Current status
- **Date**: 2026-12-06
- **Sprint**: 0
- **Week / Day**: Week 2 — retrieval hash + five-item sample + validate green
- **Gate status**: Week 1 founder gate CLOSED. Public harness expanding. Rubric draft present.

## Small-commit boundary (binding from 2026-12-06)
- **Direct to main** (after `make test` / local pytest green): `harness/`, `tests/`, `scripts/`, `docs/` (non-metrics), `SECURITY.md`, `PROGRESS.md`.
- **Branch + PR required**: `reliability-core/`, `docs/metrics.yaml`, `evalset/schema.json`, `scorecard/PREREGISTRATION.md`, `PLAN.md`, any ADR, any file delete, dependency declaration changes, anything in `kouka-private`.

## This run (2026-12-06 late)
- Added `compute_retriever_config_hash()` to `reliability-core/retrieval.py` (Handoff 2.2 skeleton; hashes public stub yaml deterministically).
- Extended `tests/test_retrieval.py` with hash determinism + 5 known queries (Handoff 2.3) on public fixtures.
- Created `evalset/five_item_sample.jsonl` (5 illustrative items from rubric draft examples; public_dev split, not gold).
- `python scripts/validate_evalset.py` now reports 9 items, 0 schema errors, OK:9 (anchor map skipped in public).
- No private data touched. No gold items authored.

## Next steps
1. **Founder F1:** review/sign rubric draft (`docs/founder/RUBRIC_DRAFT_2026-12-06.md`) — still critical path for real gold-set.
2. **Founder F2:** sign P1–P4 on PR #9 by Wednesday.
3. **Founder F3:** second expert contract (target Thursday).
4. Engineer: open PR for reliability-core changes (hash + tests); after founder rubric sign-off, support gold-set validation (IDs/codes only).
5. Continue 2.5 adapters / 2.6 runner polish; seal tooling skeleton in private.

## Blockers
- Rubric still draft (not founder-signed) → no private gold authoring.
- kouka-private accessible via PAT.

## Gate notes
- Denylist enforced. Training isolation intact. Method naming matches implementation (weighted blend). Five-item sample validates clean.
