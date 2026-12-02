# Kouka Progress Log

## Current status
- **Date**: 2026-12-02 (midday — ratchet real, ADR-006 pure + enforced)
- **Sprint**: 0
- **Week / Day**: Week 1 close-out. Coverage ratchet is real (no continue-on-error). Founder gate #4 still open.
- **Gate status**: Measured **~57%**. Ratchet **≥56%**. Standing target 80% via `test-strict`. Founder gate remains only path to Week 2.

## This run
- **Coverage**: No decorative waiver. CI and `make test` use `--cov-fail-under=56` (ratchet from measured ~57%). Raising the floor requires measured increase first.
- **Generators**: Writer owns repro copy; wrapper is alias only.
- **ADR-006**: `verify_retriever_seal()` pure function (unit-tested in-process) + runner refuses on mismatch when `--seal` is set. Enforced, not documented-only.
- Week 2: split runner orchestration vs CLI so matrix logic is in-process testable and the ratchet can climb toward 80%.
- No private data.

## Next steps
1. **Founder**: close #4 (PLAN.md Rule 1(b) explicit decision; corpus; experts; ZDR).
2. Week 2 engineer: runner pure-orchestration refactor → raise ratchet.
3. After gate: gold-set validation (IDs/codes only) + retriever pin at freeze.

## Blockers
- Founder gate #4

## Gate notes
- Week 2 blocked on founder checklist.
- Private paths only in kouka-private.
