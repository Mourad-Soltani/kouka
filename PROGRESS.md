# Kouka Progress Log

## Current status
- **Date**: 2026-12-08
- **Sprint**: 0
- **Week / Day**: Week 2 — near-duplicate unit tests added
- **Gate status**: Week 1 CLOSED. F1 rubric accepted. F2 P1–P4 signed. Five-item public sample authored and validate_evalset green. Seal tooling (2.8) + runner --mode=final wire complete and tests green. Private path refuse stub live and tested. 1.14b package ready; outbound send still human-only. Working tree clean.

## Small-commit boundary (binding)
- **Direct to main** (after tests green): `harness/`, `tests/`, `scripts/`, `docs/` (non-metrics), `SECURITY.md`, `PROGRESS.md`, public `evalset/*.jsonl` samples.
- **Branch + PR**: `reliability-core/`, `docs/metrics.yaml`, `evalset/schema.json`, `scorecard/PREREGISTRATION.md`, `PLAN.md`, any ADR, deletes, dependency changes, kouka-private.

## This run (2026-12-08 continued)
- Added unit tests for Jaccard near-duplicate flagging in `tests/test_validate_evalset.py` (identical, disjoint, partial, high-sim flag, low-sim no-flag).
- All 14 validate_evalset tests green. No private data, no gold text. IDs/codes only.
- Private repo `kouka-private` still 404 with current token (not created or inaccessible). No private commits.

## Next steps (pick up next run)
1. Founder: send 1.14b package (`docs/founder/SECOND_EXPERT_1_14b_2026-12-06.md`) to a **named** counterparty and record the contact. Only remaining non-automatable founder task. Target signature by 2026-12-11.
2. Engineer: expand public fixture coverage (more near-dup or schema edge cases) or continue gold-support validation scaffolding. Consider public_dev sample expansion if expert capacity allows.
3. Merge or close PR #10 (retrieval hash) if still open and clean; otherwise leave for review.
4. Create or grant access to private repo `kouka-private` if still missing; private corpus / gold work remains PAT-scoped there.
5. No Week 3 baselines until integrity checklist is otherwise green.

## Blockers
- Named second expert not yet contacted (founder action).
- Private repo not accessible / not created with provided token.
- GitHub connector lacks write/merge permissions; used PAT for this commit.

## Gate notes
- Denylist enforced. No private_gold text in public repo.
- dense_stub / fusion per ADR-007. Config hash stub live; full freeze hash at Week 4.
- Seal tooling skeleton + full verify_manifest in runner --mode=final present and tested; default public surface now one-command.
- Private path refuse stub (2.8) now enforced in runner and tested.
- Metrics coverage (citation, correctness, abstention, cost, latency) has unit tests on public fixtures.
- Adapter edge cases (empty inputs, ZDR header) covered.
- Near-duplicate flagging now in validate_evalset.py (lexical proxy) + unit-tested.
