# Kouka Progress Log

## Current status
- **Date**: 2026-12-07 (afternoon)
- **Sprint**: 0
- **Week / Day**: Week 2 — seal tooling skeleton (2.8) added
- **Gate status**: Week 1 CLOSED. F1 rubric accepted. F2 P1–P4 **signed**. Five-item public sample authored and validate_evalset green. 1.14b package ready; outbound send still human-only.

## Small-commit boundary (binding)
- **Direct to main** (after tests green): `harness/`, `tests/`, `scripts/`, `docs/` (non-metrics), `SECURITY.md`, `PROGRESS.md`, public `evalset/*.jsonl` samples.
- **Branch + PR**: `reliability-core/`, `docs/metrics.yaml`, `evalset/schema.json`, `scorecard/PREREGISTRATION.md`, `PLAN.md`, any ADR, deletes, dependency changes, kouka-private.

## This run (afternoon engineering 2026-12-07)
- Added `scripts/build_seal.py` and `scripts/verify_seal.py` (Handoff 2.8 skeleton): manifest of file SHA-256s + verify that refuses on mismatch/missing.
- Added `tests/test_seal_tooling.py` covering round-trip, tamper, and missing-file cases.
- Runner already refuses `--mode=final` without a valid seal (ADR-006 path); full private_gold decrypt refusal remains private-repo work.
- No private data, prompts, gold text, or seals committed to public.

## Next steps (pick up next run)
1. Founder: send 1.14b package (`docs/founder/SECOND_EXPERT_1_14b_2026-12-06.md`) to a **named** counterparty and record the contact. Only remaining non-automatable founder task. Target signature by 2026-12-11.
2. Engineer: expand metrics unit tests (2.7) if capacity; continue gold-support validation (IDs/codes only); wire verify_seal into runner --mode=final for the full file manifest.
3. Confirm private-repo access for next private-path work (rotate PAT per SECURITY.md if exposed).
4. No Week 3 baselines until integrity checklist is otherwise green.

## Blockers
- Named second expert not yet contacted (founder action).
- Private corpus / gold work remains PAT-scoped to kouka-private.

## Gate notes
- Denylist enforced. No private_gold text in public repo.
- dense_stub / fusion per ADR-007. Config hash stub live; full freeze hash at Week 4.
- Seal tooling skeleton now present; full seal (including private artifacts) lands with freeze in Week 7.

## This run (evening engineering 2026-12-07)
- Wired full `verify_manifest` from scripts/verify_seal.py into `harness/runner.py` for `--mode=final` / `--seal`.
- Runner now refuses on any file mismatch or missing sealed file (beyond the previous ADR-006 retriever-only check).
- No private data committed. Seal skeleton remains public-only.

## Next steps (pick up next run)
1. Founder: send 1.14b package to a named counterparty and record contact. Target signature by 2026-12-11.
2. Engineer: expand metrics unit tests (2.7) covering citation, correctness, abstention on hand-scored fixtures; add private_gold decrypt refusal stub in private repo if authorized.
3. Confirm private-repo PAT still valid; rotate if exposed.
4. No Week 3 baselines until integrity checklist green.
