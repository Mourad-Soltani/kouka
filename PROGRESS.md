# Kouka Progress Log

## Current status
- **Date**: 2026-12-02 (late morning — engineer findings fix run)
- **Sprint**: 0
- **Week / Day**: Week 1 close-out. Engineer findings 2–5 addressed. Founder gate #4 still open.
- **Gate status**: PLAN.md arithmetic flagged (founder 1.15). Denylist hole closed. make smoke = full matrix. Coverage gate added. Memo scaffolded and linkable from #4.

## This run
- **PLAN.md**: Added critical HTML comment at top flagging $4M-vs-$6M error; does not expand binding text (founder-owned).
- **docs/instructions/week-01-closeout-v2.md**: Scaffold memo so issue #4 has a live target (finding #2).
- **Denylist**: Added `evalset/corpus/` and `evalset/anchor_map` to CI patterns; added `tests/test_denylist.py`.
- **Makefile**: `smoke` now runs `--mode=smoke --models=all --condition=all` (24-row matrix). `test` includes `--cov=harness --cov-fail-under=80`.
- **.github/workflows/coverage.yml**: New job enforcing the coverage standard.
- No private data. Working tree clean after commit.

## Next steps
1. **Founder**: close #4 (especially PLAN.md rewrite with correct Rule 1(b) numbers; 1.6; 1.14; 1.16).
2. Optional next engineer: consolidate generator scripts (finding #6); report actual coverage % once CI runs.
3. After gate: Week 2 gold-set validation (IDs/codes only) + retriever work.

## Blockers
- Founder gate #4
- Forbidden until gate closes: gold items, real baselines, reliability-core beyond interfaces, completing PLAN.md binding text

## Gate notes
- Week 2 does not start until readiness checklist fully checked.
- Private paths exclusively in kouka-private; denylist CI + tests enforce.
