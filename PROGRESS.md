# Kouka Progress Log

## Current status
- **Date**: 2026-12-02 (morning — Week 1 close-out)
- **Sprint**: 0
- **Week / Day**: Week 1 close-out per founder memo v2. E1–E7 complete. B-work next while founder gate open.
- **Gate status**: Engineer E1–E7 merged this run. Founder items 1.6 / 1.14 / 1.15 / 1.16 remain open (tracked in #4). Week 2 readiness checklist NOT met — do not start gold-set work.

## This run (2026-12-02)
- **E1**: scorecard/ scaffold (PREREGISTRATION.md template, scorecard.md, repro/, README)
- **E2**: scripts/gen_metrics_docs.py (idempotent; copies METHODOLOGY to scorecard/repro)
- **E3**: .github/workflows/regression.yml (trivial pass when split empty)
- **E4**: denylist.yml strengthened for private_gold / calibration / corpus patterns
- **E5**: scripts/validate_evalset.py full rule set + tests/test_validate_evalset.py (11 tests green with ZDR suite)
- **E6**: ZDR gates in openai_adapter + anthropic_adapter; NotConfiguredForBaseline; tests/test_adapters_zdr.py
- **E7**: Single tracking issue #4 created; #1–#3 closed as superseded
- Working tree clean after this commit. No private data.

## Next steps (this week while blocked)
1. **B1**: Extend runner.py --mode=smoke to 3 items × 2 adapters × 2 conditions × 2 runs → 24-row scores.json
2. **B2**: Full citation.py unit tests against hand-scored fixtures
3. **B3**: cost.py + latency.py with price-table loader
4. **B4**: Expand test_runner_smoke for 24-row matrix
5. **B5**: Fill PREREGISTRATION.md template (except prompt hashes / judge / P1–P4)
6. **B6** (optional): ADR self-verification vs cross-model verifier
7. **Founder**: close #4 checklist (1.6, 1.14, 1.15, 1.16) before Week 2 Monday

## Blockers
- Founder gate #4 (corpus freeze, experts, PLAN.md binding text, ZDR agreements)
- Explicitly forbidden until gate closes: gold items, baselines on any split, reliability-core beyond interfaces, threshold tuning, completing PLAN.md

## Gate notes
- Week 2 does not start until §3 readiness checklist fully checked (memo).
- Slip of Week 2 propagates to Week 8 kill and Week 12 certification dates.
- Private paths exclusively in kouka-private; denylist CI enforces.
