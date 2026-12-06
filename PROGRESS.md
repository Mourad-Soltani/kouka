# Kouka Progress Log

## Current status
- **Date**: 2026-12-06
- **Sprint**: 0
- **Week / Day**: Week 2 — ADR-007 fusion pin; credential rotation; founder path open
- **Gate status**: Week 1 founder gate CLOSED. Placeholder validation green; real five-item sample pending F1 and founder authorship. No gold items authored.

## Small-commit boundary (binding from 2026-12-06)
- **Direct to main** (after `make test` / local pytest green): `harness/`, `tests/`, `scripts/`, `docs/` (non-metrics), `SECURITY.md`, `PROGRESS.md`.
- **Branch + PR required**: `reliability-core/`, `docs/metrics.yaml`, `evalset/schema.json`, `scorecard/PREREGISTRATION.md`, `PLAN.md`, any ADR, any file delete, dependency declaration changes, anything in `kouka-private`.
- **Exception closed**: commit `dc9e8a0` classified as **advance (stub → RRF)**, not modification of a frozen surface. **From the next reliability-core change: branch + PR, no exceptions.**

## This run (2026-12-06 E1–E5)
- **E1** ADR-007 committed: fusion = weighted RRF (k=60, BM25=0.4, dense=0.6). Pure RRF and weighted-score blend rejected with one-line rationales. `reliability-core/retrieval.py` docstring cites ADR-007.
- **E2** `docs/retriever_config.yaml` pinned: fusion/k/weights; `config_sha256: null`. Seal path unchanged (ADR-006 tests still apply).
- **E3** PROGRESS text corrected: placeholder validation green; real five-item sample pending F1 and founder authorship. No gold items authored.
- **E4** `dc9e8a0` classified advance (stub → RRF). Next reliability-core change requires branch + PR. (Issue #4 live comment blocked by integration scope 403 — classification recorded here.)
- **E5** SECURITY.md: PAT used 2026-12-06 recorded as compromised/revoked; deploy-key plan + fingerprint; founder owns all private-repo writes.

## Founder actions recorded this run
- **F1**: Rubric acceptance recorded (`docs/founder/RUBRIC_ACCEPTED_2026-12-06.md`).
- **F3**: Slip decision (b) — second expert contract not sent as of 2026-12-06 10:21 CET. Inter-annotator slips → Week 2 ends Dec 18 → Week 12 moves unless cured Monday. Silence not taken; decision explicit.
- **F4**: Real five-item sample authorship deferred to founder Monday EOD per sequence (after F1). Engineer does not author gold items.

## Next steps
1. Founder: cure F3 (send second expert contract) or confirm slip (b) remains.
2. Founder Monday: F1 already accepted; author 5 real gold items (F4) against accepted rubric.
3. Engineer Monday PM: validate five real items with `scripts/validate_evalset.py` — green or red only.
4. Founder Wednesday: sign P1–P4 on PR #9 (F2).
5. From next reliability-core change: branch + PR only.

## Blockers
- F3 second expert contract (or confirmed slip).
- Real five-item sample not yet authored (founder F4).
- GitHub connected tools: issues:write / comment scope missing (403 on Issue #4).

## Gate notes
- Denylist enforced. Training isolation intact. Fusion = weighted RRF (ADR-007).
- Dual repos exist; private corpus-frozen tagged on starter public-domain set.
- No gold-set items beyond placeholders until rubric accepted (done) AND validate_evalset green on founder-authored five real items.
