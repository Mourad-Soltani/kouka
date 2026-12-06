# Kouka Progress Log

## Current status
- **Date**: 2026-12-06 (evening engineering)
- **Sprint**: 0
- **Week / Day**: Week 2 — engineer expanded 2.1–2.3 on public path; founder items closed
- **Gate status**: Week 1 CLOSED. F1 rubric accepted. F2 P1–P4 **signed**. Five-item public sample authored. 1.14b package ready; outbound send still human-only.

## Small-commit boundary (binding)
- **Direct to main** (after tests green): `harness/`, `tests/`, `scripts/`, `docs/` (non-metrics), `SECURITY.md`, `PROGRESS.md`, public `evalset/*.jsonl` samples.
- **Branch + PR**: `reliability-core/`, `docs/metrics.yaml`, `evalset/schema.json`, `scorecard/PREREGISTRATION.md`, `PLAN.md`, any ADR, deletes, dependency changes, kouka-private.

## This run (evening engineering)
- Wired public HybridRetriever into `harness/runner.py` C2 paths (matrix + single). Passages now come from weighted-RRF retrieval on public fixtures instead of hardcoded strings.
- Added `compute_retriever_config_hash()` stub in `reliability-core/retrieval.py` (Handoff 2.2). Deterministic SHA-256 of `docs/retriever_config.yaml`; rebuild reproduces it. Embedding revision + index-build hash deferred to Week 4 freeze.
- Added unit test `test_config_hash_deterministic` (6 retrieval tests now green).
- Smoke test (`--condition=c2`) still writes `baselines/results/smoke/scores.json`.
- No private data, prompts, gold text, or seals committed to public.

## Next steps (pick up 2026-12-07)
1. Founder: send 1.14b package to a **named** counterparty (only remaining non-automatable founder task for Week 2 gate quality).
2. Engineer: keep validate_evalset.py green on five-item sample; continue gold support IDs/codes only. Expand remaining adapters (2.5) and runner polish (2.6) if capacity.
3. Close or merge any open PR that still carries unsigned P1–P4 (now signed on main).
4. Seal tooling (2.8) expand once more artifacts exist. Confirm private-repo PAT still valid for morning run.
5. No Week 3 baselines until integrity checklist otherwise green.

## Blockers
- Named second expert not yet contacted.
- Private corpus work still PAT-scoped; rotate token per SECURITY.md if this PAT was exposed in chat.

## Gate notes
- Denylist enforced. No private_gold text in public repo.
- dense_stub / fusion per ADR-007. Config hash stub live; full freeze hash at Week 4.
