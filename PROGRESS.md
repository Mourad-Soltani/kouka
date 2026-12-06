# Kouka Progress Log

## Current status
- **Date**: 2026-12-06 (evening founder close)
- **Sprint**: 0
- **Week / Day**: Week 2 — founder items closed where possible; engineer validate path unblocked on public sample
- **Gate status**: Week 1 CLOSED. F1 rubric accepted. F2 P1–P4 **signed**. Five-item public sample authored. 1.14b package ready; outbound send still human-only.

## Small-commit boundary (binding)
- **Direct to main** (after tests green): `harness/`, `tests/`, `scripts/`, `docs/` (non-metrics), `SECURITY.md`, `PROGRESS.md`, public `evalset/*.jsonl` samples.
- **Branch + PR**: `reliability-core/`, `docs/metrics.yaml`, `evalset/schema.json`, `scorecard/PREREGISTRATION.md`, `PLAN.md`, any ADR, deletes, dependency changes, kouka-private.
- Note: tonight’s PREREGISTRATION sign-off is a founder methodology commit — landed via founder branch + PR preferred; if direct, treat as exception logged here for solo founder signature only.

## This run (founder acting)
- Signed P1–P4 in PREREGISTRATION.md (F2 / 1.18).
- Second-expert package + fallback slip rules (`SECOND_EXPERT_1_14b_2026-12-06.md`); earlier slip (b) revoked in favor of send path.
- Authored `evalset/five_item_sample.jsonl` (5 public_dev items, not private_gold).
- Updated expert checklist + `FOUNDER_CLOSE_2026-12-06.md`.

## Next steps
1. Founder: send 1.14b package to a **named** counterparty (only remaining non-automatable founder task for Week 2 gate quality).
2. Engineer: run `validate_evalset.py` on five-item sample; keep green; then gold support IDs/codes only.
3. Close or merge PR #9 once main carries signed P1–P4 (avoid duplicate TBD).
4. No Week 3 baselines until signed P1–P4 present (now true) and integrity checklist otherwise green.

## Blockers
- Named second expert not yet contacted.
- Private corpus work still PAT-scoped; rotate token per SECURITY.md if this PAT was exposed in chat.

## Gate notes
- Denylist enforced. No private_gold text in public repo.
- dense_stub / fusion per ADR-007 on reliability-core (see prior commits).
