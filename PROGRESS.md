# Kouka Progress Log

## Current status
- **Date**: 2026-12-07 (evening)
- **Sprint**: 0
- **Week / Day**: Week 2 — seal verification path fixed; metrics 2.7 complete
- **Gate status**: Week 1 CLOSED. F1 rubric accepted. F2 P1–P4 signed. Five-item public sample authored and validate_evalset green. Seal tooling (2.8) + runner --mode=final wire complete and tests green. 1.14b package ready; outbound send still human-only.

## Small-commit boundary (binding)
- **Direct to main** (after tests green): `harness/`, `tests/`, `scripts/`, `docs/` (non-metrics), `SECURITY.md`, `PROGRESS.md`, public `evalset/*.jsonl` samples.
- **Branch + PR**: `reliability-core/`, `docs/metrics.yaml`, `evalset/schema.json`, `scorecard/PREREGISTRATION.md`, `PLAN.md`, any ADR, deletes, dependency changes, kouka-private.

## This run (2026-12-07 evening — finish morning partial)
- Fixed `tests/test_adr006_seal.py` so subprocess refuse path matches full seal verification (Handoff 2.8) that now runs before the pure ADR-006 check.
- All public tests green (116 passed). Working tree left clean.
- No private data, prompts, gold text, or seals committed to public.

## Next steps (pick up next run — 2026-12-08)
1. Founder: send 1.14b package (`docs/founder/SECOND_EXPERT_1_14b_2026-12-06.md`) to a **named** counterparty and record the contact. Only remaining non-automatable founder task. Target signature by 2026-12-11.
2. Engineer: continue gold-support validation (IDs/codes only). If capacity, add private_gold decrypt-refusal stub (runner must refuse load of private paths unless seal verifies — Handoff 2.8). Or polish remaining public adapter edge cases.
3. Confirm private-repo PAT still valid; rotate if exposed.
4. No Week 3 baselines until integrity checklist is otherwise green.

## Blockers
- Named second expert not yet contacted (founder action).
- Private corpus / gold work remains PAT-scoped to kouka-private.

## Gate notes
- Denylist enforced. No private_gold text in public repo.
- dense_stub / fusion per ADR-007. Config hash stub live; full freeze hash at Week 4.
- Seal tooling skeleton + full verify_manifest in runner --mode=final present and tested.
- Metrics coverage (citation, correctness, abstention, cost, latency) has unit tests on public fixtures.
