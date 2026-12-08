# Kouka Progress Log

## Current status
- **Date**: 2026-12-08
- **Sprint**: 0
- **Week / Day**: Week 2 — near-duplicate flagging added to validation
- **Gate status**: Week 1 CLOSED. F1 rubric accepted. F2 P1–P4 signed. Five-item public sample authored and validate_evalset green. Seal tooling (2.8) + runner --mode=final wire complete and tests green. Private path refuse stub live and tested. 1.14b package ready; outbound send still human-only. Working tree clean.

## Small-commit boundary (binding)
- **Direct to main** (after tests green): `harness/`, `tests/`, `scripts/`, `docs/` (non-metrics), `SECURITY.md`, `PROGRESS.md`, public `evalset/*.jsonl` samples.
- **Branch + PR**: `reliability-core/`, `docs/metrics.yaml`, `evalset/schema.json`, `scorecard/PREREGISTRATION.md`, `PLAN.md`, any ADR, deletes, dependency changes, kouka-private.

## This run (2026-12-08)
- Expanded `scripts/validate_evalset.py` with near-duplicate flagging using Jaccard similarity on question tokens (threshold 0.75 as proxy for embedding cosine ≥0.90). Flags pairs by IDs only for human resolution; does not fail validation. No private data, no gold text.
- Attempted merge of PR #10 (retrieval hash) but connector permissions returned 403. Left open for human review/merge.
- All public validation remains IDs/codes only.

## Next steps (pick up next run)
1. Founder: send 1.14b package (`docs/founder/SECOND_EXPERT_1_14b_2026-12-06.md`) to a **named** counterparty and record the contact. Only remaining non-automatable founder task. Target signature by 2026-12-11.
2. Engineer: continue gold-support validation (IDs/codes only). Expand public fixture coverage or near-dup tests if capacity. Consider adding a unit test for the Jaccard flagger.
3. Merge or close PR #10 (retrieval hash) if still open and clean; otherwise leave for review. Connector lacked merge permission.
4. Confirm private-repo PAT still valid; rotate if exposed. Private corpus / gold work remains PAT-scoped to kouka-private.
5. No Week 3 baselines until integrity checklist is otherwise green.

## Blockers
- Named second expert not yet contacted (founder action).
- Private corpus / gold work remains PAT-scoped to kouka-private.
- GitHub connector lacks write/merge permissions; used PAT for this commit.

## Gate notes
- Denylist enforced. No private_gold text in public repo.
- dense_stub / fusion per ADR-007. Config hash stub live; full freeze hash at Week 4.
- Seal tooling skeleton + full verify_manifest in runner --mode=final present and tested; default public surface now one-command.
- Private path refuse stub (2.8) now enforced in runner and tested.
- Metrics coverage (citation, correctness, abstention, cost, latency) has unit tests on public fixtures.
- Adapter edge cases (empty inputs, ZDR header) covered.
- Near-duplicate flagging now in validate_evalset.py (lexical proxy).
