# Kouka Progress Log

## Current status
- **Date**: 2026-12-02 (midday — ratchet + ADR-006 enforce + generator collapse)
- **Sprint**: 0
- **Week / Day**: Week 1 close-out. Coverage is a real ratchet, not decorative. Founder gate #4 still open.
- **Gate status**: Engineering Week 1 credible at 54% with ratchet ≥53%. Founder gate remains only path to Week 2.

## This run
- **Coverage**: Replaced `continue-on-error: true` with a **ratchet** (`--cov-fail-under=53` in `make test` and CI). 80% remains `test-strict` / standing target. No regression allowed; raise the floor only when measured coverage rises.
- **Generators**: Folded repro `METHODOLOGY.md` copy into `generate_methodology.py` (the writer). `gen_metrics_docs.py` is now a one-line alias so memo text still works; no logic lives there.
- **ADR-006**: Hash check **implemented** in `harness.runner` when `--seal` is set; mismatch exits 2. Tests in `tests/test_adr006_seal.py`. Not decorative.
- Runner pure-orchestration refactor deferred to Week 2 (~2–3h) so in-process coverage can count toward 80%.
- No private data.

## Next steps
1. **Founder**: close #4 (PLAN.md Rule 1(b) explicit decision; 1.6; 1.14; 1.16).
2. Week 2 engineer: split runner into pure orchestration + thin CLI; in-process tests; raise ratchet toward 80%.
3. After gate: gold-set validation (IDs/codes only) + retriever against pin contract.

## Blockers
- Founder gate #4

## Gate notes
- Week 2 blocked on founder checklist.
- Private paths only in kouka-private.
