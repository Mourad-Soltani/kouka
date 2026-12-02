# Kouka Progress Log

## Current status
- **Date**: 2026-12-02 (morning — Week 1 close-out continued)
- **Sprint**: 0
- **Week / Day**: Week 1 close-out per founder memo v2. E1–E7 complete. B1/B2/B3/B4 done this run. Founder gate still open.
- **Gate status**: Engineer E1–E7 + B1–B4 merged. Founder items 1.6 / 1.14 / 1.15 / 1.16 remain open (tracked in #4). Week 2 readiness checklist NOT met — do not start gold-set work.

## This run (2026-12-02 continued)
- **B1**: Extended `harness/runner.py` so `--mode=smoke --models=all --condition=all` produces the full 3 items × 2 adapters (OpenAI+Anthropic stubs) × 2 conditions × 2 runs = 24-row `baselines/results/smoke/scores.json`. Legacy single-path (1.12) preserved.
- **B2**: Added `tests/test_citation.py` with hand-scored fixtures covering precision/recall edge cases (empty, partial, full, unanswerable).
- **B3**: Enhanced `harness/metrics/cost.py` with `DEFAULT_PRICE_TABLE`, `load_price_table()`, and `cost_usd()`; improved `latency.py` with p50/p95. Added `tests/test_cost.py`.
- **B4**: Expanded `tests/test_runner_smoke.py` with `test_smoke_runner_full_matrix` asserting exact 24 unique combinations.
- All new tests green (`pytest tests/test_runner_smoke.py tests/test_citation.py tests/test_cost.py`).
- Working tree clean after this commit. No private data.

## Next steps (this week while blocked)
1. **B5**: Fill PREREGISTRATION.md template (except prompt hashes / judge / P1–P4)
2. **B6** (optional): ADR self-verification vs cross-model verifier
3. **Founder**: close #4 checklist (1.6, 1.14, 1.15, 1.16) before Week 2 Monday

## Blockers
- Founder gate #4 (corpus freeze, experts, PLAN.md binding text, ZDR agreements)
- Explicitly forbidden until gate closes: gold items, baselines on any split, reliability-core beyond interfaces, threshold tuning, completing PLAN.md

## Gate notes
- Week 2 does not start until §3 readiness checklist fully checked (memo).
- Slip of Week 2 propagates to Week 8 kill and Week 12 certification dates.
- Private paths exclusively in kouka-private; denylist CI enforces.
