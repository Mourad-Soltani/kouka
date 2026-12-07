# Kouka Progress Log

## Current status
- **Date**: 2026-12-07 (morning)
- **Sprint**: 0
- **Week / Day**: Week 2 — adapters 2.5 expanded (local Qwen + judges stubs); runner 2.6 helpers added
- **Gate status**: Week 1 CLOSED. F1 rubric accepted. F2 P1–P4 **signed**. Five-item public sample authored and validate_evalset green. 1.14b package ready; outbound send still human-only.

## Small-commit boundary (binding)
- **Direct to main** (after tests green): `harness/`, `tests/`, `scripts/`, `docs/` (non-metrics), `SECURITY.md`, `PROGRESS.md`, public `evalset/*.jsonl` samples.
- **Branch + PR**: `reliability-core/`, `docs/metrics.yaml`, `evalset/schema.json`, `scorecard/PREREGISTRATION.md`, `PLAN.md`, any ADR, deletes, dependency changes, kouka-private.

## This run (morning engineering 2026-12-07)
- Added `harness/adapters/local_qwen_adapter.py` (vLLM stub, Handoff 2.5).
- Added `harness/adapters/judge_adapter.py` (PrimaryJudgeAdapter third-family + SecondaryJudgeAdapter fourth-family stubs).
- Added pure helpers `interleaved_order` and `checkpoint_path` skeleton to `harness/runner.py` (2.6 / 8.2 prep).
- New tests: `tests/test_adapters_local_judge.py` + interleaved test; full suite 98 passed.
- `scripts/validate_evalset.py` still green on `evalset/five_item_sample.jsonl` (9 items, 0 schema errors).
- No private data, prompts, gold text, or seals committed to public.

## Next steps (pick up next run)
1. Founder: send 1.14b package (`docs/founder/SECOND_EXPERT_1_14b_2026-12-06.md`) to a **named** counterparty and record the contact. Only remaining non-automatable founder task. Target signature by 2026-12-11.
2. Engineer: keep validate_evalset green; expand seal tooling skeleton (2.8) or metrics unit tests (2.7) if capacity; continue gold-support validation (IDs/codes only).
3. Confirm private-repo access for next private-path work (rotate PAT per SECURITY.md if exposed).
4. No Week 3 baselines until integrity checklist is otherwise green.

## Blockers
- Named second expert not yet contacted (founder action).
- Private corpus / gold work remains PAT-scoped to kouka-private.

## Gate notes
- Denylist enforced. No private_gold text in public repo.
- dense_stub / fusion per ADR-007. Config hash stub live; full freeze hash at Week 4.
- Working tree will be clean after this commit.
