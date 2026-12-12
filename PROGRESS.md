# Kouka Progress Log

## Current status
- **Date**: 2026-12-12
- **Sprint**: 0
- **Week / Day**: Week 2 — public sample at 120 items; exact duplicates resolved; near-dup flags documented; embedding cosine pinned; metric edge-case coverage expanded; near-dup fallback tests added; adapter edge tests added
- **Gate status**: Week 1 CLOSED (public side). Private repo `kouka-private` exists and is accessible. F1 rubric accepted. F2 P1–P4 signed. Public sample at 120 items; schema-compliant, unique IDs, no exact duplicate questions. Exact near-dup pairs resolved 2026-12-11; remaining high-similarity flags (mostly chemistry symbols and geography patterns) documented as acceptable for public_dev lexical proxy in VALIDATION.md. Seal tooling (2.8) + runner --mode=final wire complete and tests green. Private path refuse stub live and tested. 1.14b package ready; outbound send still human-only. Working tree clean. Retriever config hash (2.2) on main. Near-dup now uses pinned embedding cosine (all-MiniLM-L6-v2) when available, falls back to BoW. All unit tests pass (including expanded edge cases and new adapter edges). Full suite green.

## Small-commit boundary (binding)
- **Direct to main** (after tests green): `harness/`, `tests/`, `scripts/`, `docs/` (non-metrics), `SECURITY.md`, `PROGRESS.md`, public `evalset/*.jsonl` samples.
- **Branch + PR**: `reliability-core/`, `docs/metrics.yaml`, `evalset/schema.json`, `scorecard/PREREGISTRATION.md`, `PLAN.md`, any ADR, deletes, dependency changes, kouka-private.

## This run (2026-12-12 evening)
- Confirmed full unit test suite green (prior 141 + new adapter edge tests).
- Added `tests/test_adapters_edges.py` covering ModelResponse defaults, empty question/passages on OpenAI/Anthropic stubs, and token/cost safety on stub path. No live calls. Aligns with idle coverage for 2.5 adapters.
- Verified private denylist (pre-commit + CI) and public tree free of private paths. Seals directory in private remains empty (expected until seal runs).
- No private data touched. Working tree clean after this commit.

## Next steps (pick up next run / next day)
1. **Founder (blocking)**: send 1.14b package (`docs/founder/SECOND_EXPERT_1_14b_2026-12-06.md`) to a **named** counterparty and record the contact. Target signature ASAP. This remains the only non-automatable founder gate for dual-expert gold.
2. **Engineer**: Adapter and near-dup/metric edge cases now covered. Next idle work: expand retrieval fixtures for more 2.3 cases if useful, or begin documenting remaining G1-G8 validation report format (IDs/codes only). Private corpus / gold drafting stays founder + experts only; engineer validates IDs/codes only.
3. No Week 3 baselines until integrity checklist is otherwise green (G1–G8 still pending expert authoring of private_gold).
4. Confirm private repo hash-addressed store completeness remains on track (skeleton present; seals empty until freeze).

## Blockers
- Named second expert not yet contacted (founder action). This is the primary remaining gate for Week 2 close and movement into later weeks that depend on dual-expert gold.

## Gate notes
- Denylist enforced. No private_gold text in public repo.
- dense_stub / fusion per ADR-007. Config hash stub live on main (full freeze hash at Week 4).
- Seal tooling skeleton + full verify_manifest in runner --mode=final present and tested; default public surface now one-command.
- Private path refuse stub (2.8) now enforced in runner and tested.
- Metrics coverage (citation, correctness, abstention, cost, latency) has unit tests on public fixtures, now with additional edge cases.
- Adapter edge cases (empty inputs, ZDR header, ModelResponse defaults) covered.
- Near-duplicate flagging now in validate_evalset.py (lexical Jaccard + BoW cosine stub + optional pinned embedding) + unit-tested (including fallback).
- Retriever config hash skeleton (2.2) landed via merge of PR #10.
- Public sample now at 120 / 120 target for Week 2 expansion; exact duplicates cleaned; high-sim documented.
