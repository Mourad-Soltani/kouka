# Kouka Progress Log

## Current status
- **Date**: 2026-12-11 (evening)
- **Sprint**: 0
- **Week / Day**: Week 2 — public sample expanded to 120 items; exact duplicates resolved
- **Gate status**: Week 1 CLOSED (public side). Private repo `kouka-private` exists and is accessible. F1 rubric accepted. F2 P1–P4 signed. Public sample at 120 items; schema-compliant, unique IDs, no exact duplicate questions. Exact near-dup pairs resolved this run; remaining high-similarity flags (mostly chemistry symbols and geography patterns) documented as acceptable for public_dev lexical proxy. Seal tooling (2.8) + runner --mode=final wire complete and tests green. Private path refuse stub live and tested. 1.14b package ready; outbound send still human-only. Working tree clean. Retriever config hash (2.2) on main. Near-dup reports Jaccard or BoW-cosine method.

## Small-commit boundary (binding)
- **Direct to main** (after tests green): `harness/`, `tests/`, `scripts/`, `docs/` (non-metrics), `SECURITY.md`, `PROGRESS.md`, public `evalset/*.jsonl` samples.
- **Branch + PR**: `reliability-core/`, `docs/metrics.yaml`, `evalset/schema.json`, `scorecard/PREREGISTRATION.md`, `PLAN.md`, any ADR, deletes, dependency changes, kouka-private.

## This run (2026-12-11 evening)
- Reviewed and resolved all exact-duplicate questions in `evalset/five_item_sample.jsonl` (previously 8 extras across 7 groups, including chemistry symbols, capitals, authors, atomic numbers).
- Replaced later occurrences with unique public-domain questions (e.g., bones in adult body, Frankenstein author, capital of Spain, SI force already present so avoided, carbon/oxygen/nitrogen symbols where non-colliding, etc.) while preserving schema, citations, and answerability.
- Re-ran validate_evalset: no remaining within-split exact (sim=1.00) duplicates in public sample. Remaining Jaccard >=0.75 flags are high-similarity but non-identical (chemistry symbol patterns, geography); noted as acceptable for public_dev under current lexical proxy (embedding cosine not yet pinned).
- Placeholders remain flagged cross-split as expected (excluded from real splits).
- Working tree left clean after commit.

## Next steps (pick up next run / next day)
1. **Founder (blocking)**: send 1.14b package (`docs/founder/SECOND_EXPERT_1_14b_2026-12-06.md`) to a **named** counterparty and record the contact. Target signature by 2026-12-12. This remains the only non-automatable founder gate.
2. **Engineer**: Optionally add unique-ID / malformed stress fixtures. Re-run full validate_evalset after any further sample tweaks. Optionally pin embedding model for real cosine near-dup (replace BoW stub). Harden metric unit tests or adapter edge cases if idle. Document remaining high-sim flags in VALIDATION.md if desired.
3. Private corpus / gold drafting stays founder + experts only; engineer validates IDs/codes only.
4. No Week 3 baselines until integrity checklist is otherwise green (G1–G8 still pending expert authoring of private_gold).
5. Confirm private repo hash-addressed store + denylist mirror completeness if still incomplete.

## Blockers
- Named second expert not yet contacted (founder action). This is the primary remaining gate for Week 2 close and movement into later weeks that depend on dual-expert gold.

## Gate notes
- Denylist enforced. No private_gold text in public repo.
- dense_stub / fusion per ADR-007. Config hash stub live on main (full freeze hash at Week 4).
- Seal tooling skeleton + full verify_manifest in runner --mode=final present and tested; default public surface now one-command.
- Private path refuse stub (2.8) now enforced in runner and tested.
- Metrics coverage (citation, correctness, abstention, cost, latency) has unit tests on public fixtures.
- Adapter edge cases (empty inputs, ZDR header) covered.
- Near-duplicate flagging now in validate_evalset.py (lexical Jaccard + BoW cosine stub) + unit-tested.
- Retriever config hash skeleton (2.2) landed via merge of PR #10.
- Public sample now at 120 / 120 target for Week 2 expansion; exact duplicates cleaned.
