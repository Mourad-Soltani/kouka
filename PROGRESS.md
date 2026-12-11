# Kouka Progress Log

## Current status
- **Date**: 2026-12-11 (morning)
- **Sprint**: 0
- **Week / Day**: Week 2 — public sample expanded to 70 items
- **Gate status**: Week 1 CLOSED (public side). Private repo `kouka-private` exists and is accessible via token (clone succeeded). F1 rubric accepted. F2 P1–P4 signed. Public sample expanded to 70 items; validate_evalset green on rules (schema 0 errors, unique IDs). Exact near-dup pairs resolved (Moon landing, speed-of-light wording). Seal tooling (2.8) + runner --mode=final wire complete and tests green. Private path refuse stub live and tested. 1.14b package ready; outbound send still human-only. Working tree clean. Retriever config hash (2.2) on main. Near-dup reports Jaccard or BoW-cosine method.

## Small-commit boundary (binding)
- **Direct to main** (after tests green): `harness/`, `tests/`, `scripts/`, `docs/` (non-metrics), `SECURITY.md`, `PROGRESS.md`, public `evalset/*.jsonl` samples.
- **Branch + PR**: `reliability-core/`, `docs/metrics.yaml`, `evalset/schema.json`, `scorecard/PREREGISTRATION.md`, `PLAN.md`, any ADR, deletes, dependency changes, kouka-private.

## This run (2026-12-11 morning)
- Expanded `evalset/five_item_sample.jsonl` from 60 to 70 public_dev items with additional physics (SI unit of current), literature (Pride and Prejudice author), chemistry (helium protons, freezing point, table salt), US history (Declaration of Independence year), astronomy (Earth-Sun distance), biology (heart chambers), and unanswerable fictional/missing (Wakanda capital variant, Mars capital).
- Resolved exact duplicate questions: differentiated Apollo 11 / Moon landing wording and speed-of-light phrasing.
- Unique IDs confirmed; schema-compliant by construction (answerable/unanswerable rules followed).
- Working tree left clean.

## Next steps (pick up next run / next day)
1. Founder: send 1.14b package (`docs/founder/SECOND_EXPERT_1_14b_2026-12-06.md`) to a **named** counterparty and record the contact. Only remaining non-automatable founder task. Target signature by 2026-12-12.
2. Engineer: further expand public_dev fixtures toward full 120 or add unique-ID stress / malformed fixtures. Optionally prepare embedding model pin for real cosine near-dup. Continue gold-support (IDs/codes only). Idle capacity: harden metric unit tests or adapter edge cases. Run full validate_evalset after next expansion. Sync private PROGRESS if needed. Review and resolve remaining high-similarity near-dup flags (boiling points, chemical symbols, atomic numbers) before further expansion if they persist.
3. Private corpus / gold drafting stays founder + experts only; engineer validates IDs/codes via public tools.
4. No Week 3 baselines until integrity checklist is otherwise green (G1–G8 still pending expert authoring).
5. Confirm private repo initialization completeness (hash-addressed store, denylist mirror) if incomplete.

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
