# Kouka Progress Log

## Current status
- **Date**: 2026-12-08
- **Sprint**: 0
- **Week / Day**: Week 2 — evening close, cross-split near-duplicate tagging added
- **Gate status**: Week 1 CLOSED. F1 rubric accepted. F2 P1–P4 signed. Five-item public sample authored and validate_evalset green. Seal tooling (2.8) + runner --mode=final wire complete and tests green. Private path refuse stub live and tested. 1.14b package ready; outbound send still human-only. Working tree clean. Private repo accessible.

## Small-commit boundary (binding)
- **Direct to main** (after tests green): `harness/`, `tests/`, `scripts/`, `docs/` (non-metrics), `SECURITY.md`, `PROGRESS.md`, public `evalset/*.jsonl` samples.
- **Branch + PR**: `reliability-core/`, `docs/metrics.yaml`, `evalset/schema.json`, `scorecard/PREREGISTRATION.md`, `PLAN.md`, any ADR, deletes, dependency changes, kouka-private.

## This run (2026-12-08 evening)
- Enhanced near-duplicate flagging: `find_near_duplicates` now returns `is_cross_split` flag. Reporting tags CROSS-SPLIT vs within-split; higher priority noted.
- Added unit test `test_find_near_duplicates_cross_split_tagged`. Updated prior tests for new tuple length.
- All 17 validate_evalset tests green. No private data, no gold text. IDs/codes only.
- Working tree clean. Private repo `kouka-private` confirmed accessible (has PROGRESS.md, corpus/, evalset/, etc.).

## Next steps (pick up next run / next day)
1. Founder: send 1.14b package (`docs/founder/SECOND_EXPERT_1_14b_2026-12-06.md`) to a **named** counterparty and record the contact. Only remaining non-automatable founder task. Target signature by 2026-12-11.
2. Engineer: review/merge PR #10 (retrieval hash skeleton + five-item public sample) if clean — tests green on branch. Continue gold-support (e.g., expand public_dev sample or unique-ID stress fixtures). Consider embedding cosine stub for near-dup if capacity.
3. Private corpus / gold drafting stays founder + experts only; engineer validates IDs/codes via public tools.
4. No Week 3 baselines until integrity checklist is otherwise green (G1–G8 still pending expert authoring).

## Blockers
- Named second expert not yet contacted (founder action).
- GitHub connector lacks write/merge permissions; used PAT for this commit.

## Gate notes
- Denylist enforced. No private_gold text in public repo.
- dense_stub / fusion per ADR-007. Config hash stub live; full freeze hash at Week 4.
- Seal tooling skeleton + full verify_manifest in runner --mode=final present and tested; default public surface now one-command.
- Private path refuse stub (2.8) now enforced in runner and tested.
- Metrics coverage (citation, correctness, abstention, cost, latency) has unit tests on public fixtures.
- Adapter edge cases (empty inputs, ZDR header) covered.
- Near-duplicate flagging now in validate_evalset.py (lexical proxy) + unit-tested (empty, boundary, and cross-split tagging).
