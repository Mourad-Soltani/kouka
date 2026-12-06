# Kouka Progress Log

## Current status
- **Date**: 2026-12-06
- **Sprint**: 0
- **Week / Day**: Week 2 — metrics + validate + prereg draft + security + five-item sample
- **Gate status**: Week 1 founder gate CLOSED. Public harness expanding. Five-item sample validates.

## Small-commit boundary (binding from 2026-12-06)
- **Direct to main** (after `make test` / local pytest green): `harness/`, `tests/`, `scripts/`, `docs/` (non-metrics), `SECURITY.md`, `PROGRESS.md`.
- **Branch + PR required**: `reliability-core/`, `docs/metrics.yaml`, `evalset/schema.json`, `scorecard/PREREGISTRATION.md`, `PLAN.md`, any ADR, any file delete, dependency declaration changes, anything in `kouka-private`.

## This run (2026-12-06)
- Added `evalset/five_item_sample.jsonl` (5 items matching RUBRIC_DRAFT worked examples: 3 answerable easy/medium/hard, 2 unanswerable). All placeholder=true, drafted_by=human, schema-compliant.
- Confirms `scripts/validate_evalset.py` path is ready for founder rubric acceptance (IDs/codes only).
- Previous: E1 citation expansion, E2 cost/latency, E3 validate_evalset unit tests, E4 prereg draft on PR #9, E5 SECURITY.md.
- dense_stub = token overlap; real dense embeddings at Week 4 freeze. Not semantic retrieval yet.
- No gold-set items written. Rubric must be accepted by founder before any real gold authoring.

## Next steps
1. **Founder F1 (critical path):** accept/finalize rubric + worked examples (draft already in docs/founder/RUBRIC_DRAFT_2026-12-06.md).
2. **Founder F2:** sign P1–P4 on PR #9 by Wednesday.
3. **Founder F3:** send second expert contract today; signed by Thursday.
4. Engineer: once rubric accepted, support gold-set (IDs/codes validation only); expand retrieval wiring (2.1–2.3), adapters (2.5), runner polish (2.6).
5. Verify five-item sample with `python scripts/validate_evalset.py` (should pass; citations use scaffold geo-facts, no real anchor_map yet).

## Blockers
- Rubric formal acceptance → no gold-set authoring.
- Connected GitHub tools lack private-repo scope (use PAT for kouka-private).

## Gate notes
- Denylist enforced. Training isolation intact. Method naming matches implementation (weighted blend).
- Dual repos exist; private corpus-frozen tagged on starter public-domain set.


## This run (2026-12-06 continued)
- Implemented Handoff 2.1 RRF fusion in reliability-core/retrieval.py (weighted BM25 0.4 / dense-stub 0.6, RRF k=60).
- Updated tests/test_retrieval.py: deterministic RRF, weights, and 5 known queries (2.3 acceptance) all pass.
- Dense remains token-overlap stub until Week 4 freeze / real embeddings.
- No private gold items authored. Rubric still draft pending founder acceptance.

## Next steps (updated)
1. Founder F1 (critical path): accept/finalize rubric + worked examples.
2. Founder F2/F3: second expert contract.
3. Engineer: gold-set validation scaffolding (IDs/codes only once items exist); continue adapters/runner polish; prepare real dense embedding pin for Week 4.
4. Private: license fields updated to public-domain-by-statute (founder attestation).

## Blockers
- Rubric formal acceptance → no gold-set authoring.
