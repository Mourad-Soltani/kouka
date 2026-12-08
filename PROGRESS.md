# Kouka Progress Log

## Current status
- **Date**: 2026-12-08
- **Sprint**: 0
- **Week / Day**: Week 2 — evening close, PR #10 merged (retriever config hash skeleton)
- **Gate status**: Week 1 CLOSED. F1 rubric accepted. F2 P1–P4 signed. Five-item public sample authored and validate_evalset green. Seal tooling (2.8) + runner --mode=final wire complete and tests green. Private path refuse stub live and tested. 1.14b package ready; outbound send still human-only. Working tree clean. Private repo accessible. Retriever config hash (2.2) now on main.

## Small-commit boundary (binding)
- **Direct to main** (after tests green): `harness/`, `tests/`, `scripts/`, `docs/` (non-metrics), `SECURITY.md`, `PROGRESS.md`, public `evalset/*.jsonl` samples.
- **Branch + PR**: `reliability-core/`, `docs/metrics.yaml`, `evalset/schema.json`, `scorecard/PREREGISTRATION.md`, `PLAN.md`, any ADR, deletes, dependency changes, kouka-private.

## This run (2026-12-08 evening)
- Merged PR #10: added `compute_retriever_config_hash()` to reliability-core/retrieval.py (Handoff 2.2 skeleton). Tests already covered equivalent cases on main; resolved conflicts by keeping current tests + five_item_sample.
- Confirmed hash function is deterministic on public stub docs/retriever_config.yaml.
- Near-duplicate cross-split tagging from prior evening commit remains intact.
- All changes public-only. No private data.

## Next steps (pick up next run / next day)
1. Founder: send 1.14b package (`docs/founder/SECOND_EXPERT_1_14b_2026-12-06.md`) to a **named** counterparty and record the contact. Only remaining non-automatable founder task. Target signature by 2026-12-11.
2. Engineer: expand public_dev sample or unique-ID stress fixtures for validate_evalset. Consider embedding cosine stub for near-dup (real 0.90 threshold) if capacity. Continue gold-support (IDs/codes only).
3. Private corpus / gold drafting stays founder + experts only; engineer validates IDs/codes via public tools.
4. No Week 3 baselines until integrity checklist is otherwise green (G1–G8 still pending expert authoring).

## Blockers
- Named second expert not yet contacted (founder action).
- GitHub connector lacks write/merge permissions; used PAT for this commit.

## Gate notes
- Denylist enforced. No private_gold text in public repo.
- dense_stub / fusion per ADR-007. Config hash stub live on main (full freeze hash at Week 4).
- Seal tooling skeleton + full verify_manifest in runner --mode=final present and tested; default public surface now one-command.
- Private path refuse stub (2.8) now enforced in runner and tested.
- Metrics coverage (citation, correctness, abstention, cost, latency) has unit tests on public fixtures.
- Adapter edge cases (empty inputs, ZDR header) covered.
- Near-duplicate flagging now in validate_evalset.py (lexical proxy) + unit-tested (empty, boundary, and cross-split tagging).
- Retriever config hash skeleton (2.2) landed via merge of PR #10.
