# Kouka Progress Log

## Current status
- **Date**: 2026-12-11 (evening)
- **Sprint**: 0
- **Week / Day**: Week 2 — public sample expanded to 120 items
- **Gate status**: Week 1 CLOSED (public side). Private repo `kouka-private` exists and is accessible. F1 rubric accepted. F2 P1–P4 signed. Public sample expanded to 120 items; schema-compliant, unique IDs. Exact near-dup pairs previously resolved; remaining high-similarity flags (mostly chemistry symbols and geography) noted for review. Seal tooling (2.8) + runner --mode=final wire complete and tests green. Private path refuse stub live and tested. 1.14b package ready; outbound send still human-only. Working tree clean. Retriever config hash (2.2) on main. Near-dup reports Jaccard or BoW-cosine method.

## Small-commit boundary (binding)
- **Direct to main** (after tests green): `harness/`, `tests/`, `scripts/`, `docs/` (non-metrics), `SECURITY.md`, `PROGRESS.md`, public `evalset/*.jsonl` samples.
- **Branch + PR**: `reliability-core/`, `docs/metrics.yaml`, `evalset/schema.json`, `scorecard/PREREGISTRATION.md`, `PLAN.md`, any ADR, deletes, dependency changes, kouka-private.

## This run (2026-12-11 evening)
- Expanded `evalset/five_item_sample.jsonl` from 100 to 120 public_dev items.
- Added items covering Pythagorean theorem, nitrogen boiling point, star count (unknowable), sodium symbol, Declaration of Independence year, Westeros capital (fictional), water freezing in F, Hamlet author, 2100 population (future), hydrogen atomic number, Australia capital, hexagon sides, Earth diameter (unknowable), second US President, CO2 formula, Gondor capital (fictional), speed of sound, Brazil language, helium electrons.
- Replaced exact duplicate questions (Mona Lisa, 1984) with unique alternatives.
- Mix of answerable (easy/medium) and unanswerable (future_event, fictional_entity, unknowable_precision).
- All items schema-compliant with unique sequential IDs, public-domain style knowledge, required/acceptable citation patterns.
- validate_evalset reports remaining near-dup flags (mostly pre-existing chemical symbols and geography, plus a few new at 0.75-1.00); no schema errors.
- Working tree left clean.

## Next steps (pick up next run / next day)
1. **Founder (blocking)**: send 1.14b package (`docs/founder/SECOND_EXPERT_1_14b_2026-12-06.md`) to a **named** counterparty and record the contact. Target signature by 2026-12-12. This remains the only non-automatable founder gate.
2. **Engineer**: Review remaining high-similarity near-dup flags (especially 1.00 Jaccard pairs on chemistry symbols, capitals, authors) and resolve or document as acceptable for public_dev. Optionally add unique-ID / malformed stress fixtures. Re-run full validate_evalset after any fixes. Optionally pin embedding model for real cosine near-dup. Harden metric unit tests or adapter edge cases if idle.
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
- Public sample now at 120 / 120 target for Week 2 expansion.
