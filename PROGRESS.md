# Kouka Progress Log

## Current status
- **Date**: 2026-12-11 (late afternoon)
- **Sprint**: 0
- **Week / Day**: Week 2 — public sample expanded to 100 items
- **Gate status**: Week 1 CLOSED (public side). Private repo `kouka-private` exists and is accessible. F1 rubric accepted. F2 P1–P4 signed. Public sample expanded to 100 items; schema-compliant, unique IDs. Exact near-dup pairs previously resolved. Seal tooling (2.8) + runner --mode=final wire complete and tests green. Private path refuse stub live and tested. 1.14b package ready; outbound send still human-only. Working tree clean. Retriever config hash (2.2) on main. Near-dup reports Jaccard or BoW-cosine method.

## Small-commit boundary (binding)
- **Direct to main** (after tests green): `harness/`, `tests/`, `scripts/`, `docs/` (non-metrics), `SECURITY.md`, `PROGRESS.md`, public `evalset/*.jsonl` samples.
- **Branch + PR**: `reliability-core/`, `docs/metrics.yaml`, `evalset/schema.json`, `scorecard/PREREGISTRATION.md`, `PLAN.md`, any ADR, deletes, dependency changes, kouka-private.

## This run (2026-12-11 late afternoon)
- Expanded `evalset/five_item_sample.jsonl` from 90 to 100 public_dev items.
- Added items covering iron symbol, Pride and Prejudice author, 2032 Olympics host (unanswerable), Canada capital, oxygen protons, Middle-earth capital (fictional unanswerable), American Civil War end year, ice melting point, human body atom count (unknowable unanswerable), Beethoven Symphony No. 5.
- Mix of answerable (easy/medium) and unanswerable (future_event, fictional_entity, unknowable_precision).
- All items schema-compliant with unique sequential IDs, public-domain style knowledge, required/acceptable citation patterns.
- validate_evalset reports remaining near-dup flags (mostly pre-existing chemical symbols and geography); no schema errors.
- Working tree left clean.

## Next steps (pick up next run / next day)
1. **Founder (blocking)**: send 1.14b package (`docs/founder/SECOND_EXPERT_1_14b_2026-12-06.md`) to a **named** counterparty and record the contact. Target signature by 2026-12-12. This remains the only non-automatable founder gate.
2. **Engineer**: continue expanding public_dev toward the 120-item target (or add unique-ID / malformed stress fixtures). Re-run full validate_evalset after expansion. Review any remaining high-similarity near-dup flags before further large batches. Optionally pin embedding model for real cosine near-dup. Harden metric unit tests or adapter edge cases if idle.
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
- Public sample now at 100 / ~120 target for Week 2 expansion.
