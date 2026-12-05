# Kouka Progress Log

## Current status
- **Date**: 2026-12-06
- **Sprint**: 0
- **Week / Day**: Week 2 — metrics + validate + prereg draft + security
- **Gate status**: Week 1 founder gate CLOSED. Public harness expanding.

## Small-commit boundary (binding from 2026-12-06)
- **Direct to main** (after `make test` / local pytest green): `harness/`, `tests/`, `scripts/`, `docs/` (non-metrics), `SECURITY.md`, `PROGRESS.md`.
- **Branch + PR required**: `reliability-core/`, `docs/metrics.yaml`, `evalset/schema.json`, `scorecard/PREREGISTRATION.md`, `PLAN.md`, any ADR, any file delete, dependency declaration changes, anything in `kouka-private`.

## This run (2026-12-06)
- E1: expanded `harness/metrics/citation.py` + fixtures/tests (precision, recall, mapping, abstain-excluded, wrong-source, partial, multi-citation, re-mapped).
- E2: `cost.py` (effective-date price table, API + local-GPU paths) + `latency.py` (p50/p95) + tests.
- E3: `scripts/validate_evalset.py` import-safe; unit tests for each rule (subset, resolve, placeholder, drafted_by, unanswerable).
- E4: Draft P1–P4 in PREREGISTRATION.md on branch `week2/prereg-p1-p4-draft` → PR #9 for founder signature Wednesday.
- E5: `SECURITY.md` committed (credential model, scopes, rotation, revoke).
- dense_stub = token overlap; real dense embeddings at Week 4 freeze. Not semantic retrieval yet.
- No gold-set items written. Rubric must exist and validate_evalset pass on a five-item sample first.

## Next steps
1. **Founder F1 (critical path):** rubric + worked examples — draft this weekend / Monday morning.
2. **Founder F2:** sign P1–P4 on PR #9 by Wednesday.
3. **Founder F3:** send second expert contract today; signed by Thursday.
4. Engineer: after rubric lands, build five-item sample → validate_evalset green → only then gold-set support (IDs/codes).
5. Expand 2.1–2.3 retrieval wiring; 2.5 adapters; 2.6 runner polish.

## Blockers
- Rubric absent → no gold-set authoring.
- kouka-private accessible via PAT; connected GitHub tools still lack private scope.

## Gate notes
- Denylist enforced. Training isolation intact. Method naming matches implementation (weighted blend).
