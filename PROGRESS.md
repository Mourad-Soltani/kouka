# Kouka Progress Log

## Current status
- **Date**: 2026-12-06 (evening close)
- **Sprint**: 0
- **Week / Day**: Week 2 — public-path 2.1–2.3 complete and verified; founder items closed except named 1.14b send
- **Gate status**: Week 1 CLOSED. F1 rubric accepted. F2 P1–P4 **signed**. Five-item public sample authored and validate_evalset green. 1.14b package ready; outbound send still human-only.

## Small-commit boundary (binding)
- **Direct to main** (after tests green): `harness/`, `tests/`, `scripts/`, `docs/` (non-metrics), `SECURITY.md`, `PROGRESS.md`, public `evalset/*.jsonl` samples.
- **Branch + PR**: `reliability-core/`, `docs/metrics.yaml`, `evalset/schema.json`, `scorecard/PREREGISTRATION.md`, `PLAN.md`, any ADR, deletes, dependency changes, kouka-private.

## This run (evening engineering)
- Verified morning work is complete and clean: HybridRetriever wired into `harness/runner.py` C2 paths; `compute_retriever_config_hash()` stub present; 6 retrieval tests green; smoke path still produces scores.json.
- No additional code, schema, or private-path changes. Working tree left clean for overnight.
- No private data, prompts, gold text, or seals committed to public.

## Next steps (pick up 2026-12-07 morning)
1. Founder: send 1.14b package (`docs/founder/SECOND_EXPERT_1_14b_2026-12-06.md`) to a **named** counterparty and record the contact. Only remaining non-automatable founder task for Week 2 gate quality. Target signature by 2026-12-11.
2. Engineer (morning): keep `scripts/validate_evalset.py` green on `evalset/five_item_sample.jsonl`. Continue gold-support validation (IDs/codes only; never read private_gold text). If capacity, expand remaining adapters (Handoff 2.5) and runner polish (2.6) on a direct-to-main commit after tests.
3. Confirm any open PR that still carries unsigned P1–P4 is closed or updated (P1–P4 already signed on main).
4. Seal tooling (2.8) expand only once more artifacts exist. Confirm private-repo access for morning run (rotate PAT per SECURITY.md if the token used in chat was exposed).
5. No Week 3 baselines until integrity checklist is otherwise green.

## Blockers
- Named second expert not yet contacted (founder action).
- Private corpus / gold work remains PAT-scoped to kouka-private.

## Gate notes
- Denylist enforced. No private_gold text in public repo.
- dense_stub / fusion per ADR-007. Config hash stub live; full freeze hash at Week 4.
- Working tree clean as of evening close 2026-12-06.
