# Kouka Progress Log

## Current status
- **Date**: 2026-12-02 (midday — coverage + generators + retriever pin)
- **Sprint**: 0
- **Week / Day**: Week 1 close-out. Coverage measured. Generators consolidated. Retriever pin contract added.
- **Gate status**: Founder #4 still open. Engineering Week 1 DoD complete except coverage still below 80% (measured ~43%).

## This run
- **Coverage**: Measured **~43%** on `harness` (smoke tests spawn subprocess → runner.py stays at 0% in cov). Makefile split: `test` (report only) vs `test-strict` (--cov-fail-under=80). CI reports number + soft strict step so the number is visible without hard-blocking until unit tests close the gap.
- **Thin tests**: `tests/test_metrics_stubs.py` for abstention, latency, factscore/faithfulness stubs.
- **Generators**: Removed dead `scripts/generate_metrics.py` (stdout-only duplicate). Canonical writer remains `generate_methodology.py`; `gen_metrics_docs.py` is the wrapper used by memo/CI; `check_methodology_drift.py` already calls generate_methodology.
- **ADR-006** + `docs/retriever_config.yaml`: pin contract for retriever config hash (value null until Week 4 freeze).
- No private data.

## Next steps
1. **Founder**: #4 (especially PLAN.md Rule 1(b) decision — 1(a)-only vs corrected pipeline numbers).
2. Engineer: raise coverage toward 80% with in-process runner unit tests (not only subprocess smoke); then flip CI strict to hard fail.
3. After gate: Week 2 gold-set validation + retriever build against the pin contract.

## Blockers
- Founder gate #4
- Coverage < 80% (known; gated soft until tests land)

## Gate notes
- Week 2 blocked on founder checklist.
- Private paths only in kouka-private.
