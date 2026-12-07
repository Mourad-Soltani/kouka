# Kouka Progress Log

## Current status
- **Date**: 2026-12-07 (afternoon continued)
- **Sprint**: 0
- **Week / Day**: Week 2 — metrics unit tests expanded (2.7)
- **Gate status**: Week 1 CLOSED. F1 rubric accepted. F2 P1–P4 signed. Five-item public sample authored and validate_evalset green. Seal tooling (2.8) + runner --mode=final wire complete. 1.14b package ready; outbound send still human-only.

## Small-commit boundary (binding)
- **Direct to main** (after tests green): `harness/`, `tests/`, `scripts/`, `docs/` (non-metrics), `SECURITY.md`, `PROGRESS.md`, public `evalset/*.jsonl` samples.
- **Branch + PR**: `reliability-core/`, `docs/metrics.yaml`, `evalset/schema.json`, `scorecard/PREREGISTRATION.md`, `PLAN.md`, any ADR, deletes, dependency changes, kouka-private.

## This run (2026-12-07 afternoon — metrics 2.7)
- Added `tests/test_correctness.py` covering exact-match, variants, abstain/parse-fail zeroing, and no-gold cases.
- Expanded `tests/test_metrics_stubs.py` with additional abstention TPR/FPR edge cases (partial, none-hit, all-FPR, empty answerable).
- No private data, prompts, gold text, or seals committed to public.
- Commits: d392429 (correctness tests), 93d930b (abstention expand).

## Next steps (pick up next run)
1. Founder: send 1.14b package (`docs/founder/SECOND_EXPERT_1_14b_2026-12-06.md`) to a **named** counterparty and record the contact. Only remaining non-automatable founder task. Target signature by 2026-12-11.
2. Engineer: continue gold-support validation (IDs/codes only); if capacity, wire any remaining public adapter polish or retrieval fixture loading. Private_gold decrypt refusal stub remains private-repo work.
3. Confirm private-repo PAT still valid; rotate if exposed (token was used this run).
4. No Week 3 baselines until integrity checklist is otherwise green.

## Blockers
- Named second expert not yet contacted (founder action).
- Private corpus / gold work remains PAT-scoped to kouka-private.

## Gate notes
- Denylist enforced. No private_gold text in public repo.
- dense_stub / fusion per ADR-007. Config hash stub live; full freeze hash at Week 4.
- Seal tooling skeleton + full verify_manifest in runner --mode=final present.
- Metrics coverage (citation, correctness, abstention) now has dedicated unit tests on public fixtures.
