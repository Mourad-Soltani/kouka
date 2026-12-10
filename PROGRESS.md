# Kouka Progress Log

## Current status
- **Date**: 2026-12-10
- **Sprint**: 0
- **Week / Day**: Week 2 — morning expand public sample to 35 items
- **Gate status**: Week 1 CLOSED. F1 rubric accepted. F2 P1–P4 signed. Public sample expanded to 35 items; validate_evalset green on rules (schema 0 errors, unique IDs). Seal tooling (2.8) + runner --mode=final wire complete and tests green. Private path refuse stub live and tested. 1.14b package ready; outbound send still human-only. Working tree clean. Private repo accessible. Retriever config hash (2.2) on main. Near-dup reports Jaccard or BoW-cosine method.

## Small-commit boundary (binding)
- **Direct to main** (after tests green): `harness/`, `tests/`, `scripts/`, `docs/` (non-metrics), `SECURITY.md`, `PROGRESS.md`, public `evalset/*.jsonl` samples.
- **Branch + PR**: `reliability-core/`, `docs/metrics.yaml`, `evalset/schema.json`, `scorecard/PREREGISTRATION.md`, `PLAN.md`, any ADR, deletes, dependency changes, kouka-private.

## This run (2026-12-10 morning)
- Expanded `evalset/five_item_sample.jsonl` from 30 to 35 public_dev items with additional history (Wright brothers flight), math (Pythagorean theorem), biology (mitochondria function), unanswerable (Atlantis 2099 census), and astronomy (largest planet). All public-domain style, deliberately dissimilar from existing items.
- validate_evalset confirms 0 schema errors, unique IDs, expected near-dup flags only against placeholders (CROSS-SPLIT logged).
- Unit tests for validate_evalset remain green. No private data, no gold text committed.

## Next steps (pick up next run / next day)
1. Founder: send 1.14b package (`docs/founder/SECOND_EXPERT_1_14b_2026-12-06.md`) to a **named** counterparty and record the contact. Only remaining non-automatable founder task. Target signature by 2026-12-11.
2. Engineer: further expand public_dev fixtures toward full 120 or add unique-ID stress / malformed fixtures. Optionally prepare embedding model pin for real cosine near-dup. Continue gold-support (IDs/codes only). Idle capacity: harden metric unit tests or adapter edge cases.
3. Private corpus / gold drafting stays founder + experts only; engineer validates IDs/codes via public tools.
4. No Week 3 baselines until integrity checklist is otherwise green (G1–G8 still pending expert authoring).

## Blockers
- Named second expert not yet contacted (founder action).

## Gate notes
- Denylist enforced. No private_gold text in public repo.
- dense_stub / fusion per ADR-007. Config hash stub live on main (full freeze hash at Week 4).
- Seal tooling skeleton + full verify_manifest in runner --mode=final present and tested; default public surface now one-command.
- Private path refuse stub (2.8) now enforced in runner and tested.
- Metrics coverage (citation, correctness, abstention, cost, latency) has unit tests on public fixtures.
- Adapter edge cases (empty inputs, ZDR header) covered.
- Near-duplicate flagging now in validate_evalset.py (lexical Jaccard + BoW cosine stub) + unit-tested (empty, boundary, cross-split, cosine method).
- Retriever config hash skeleton (2.2) landed via merge of PR #10.
