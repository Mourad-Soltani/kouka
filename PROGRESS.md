# Kouka Progress Log

## Current status
- **Date**: 2026-12-02 (morning — Week 1 close-out continued)
- **Sprint**: 0
- **Week / Day**: Week 1 close-out per founder memo v2. E1–E7 complete. B1/B2/B3/B4 done. B5 done this run. Founder gate still open.
- **Gate status**: Engineer E1–E7 + B1–B5 merged. Founder items 1.6 / 1.14 / 1.15 / 1.16 remain open (tracked in #4). Week 2 readiness checklist NOT met — do not start gold-set work.

## This run (2026-12-02 continued)
- **B5**: Filled scorecard/PREREGISTRATION.md template with binding definitions from ENGINEERING_HANDOFF.md §3 (conditions/models/configs, sampling policy, statistical analysis plan, Go/No-Go rule, metric source). Prompt hashes, judge models, and P1–P4 remain TBD as specified.
- Working tree clean after this commit. No private data.

## Next steps (this week while blocked)
1. **B6** (optional): ADR self-verification vs cross-model verifier (or other open D decisions if still open)
2. **Founder**: close #4 checklist (1.6, 1.14, 1.15, 1.16) before Week 2 Monday
3. Once gate closes: begin Week 2 gold-set validation path (engineer ID/code only) and retriever work

## Blockers
- Founder gate #4 (corpus freeze, experts, PLAN.md binding text, ZDR agreements)
- Explicitly forbidden until gate closes: gold items, baselines on any split, reliability-core beyond interfaces, threshold tuning, completing PLAN.md

## Gate notes
- Week 2 does not start until §3 readiness checklist fully checked (memo).
- Slip of Week 2 propagates to Week 8 kill and Week 12 certification dates.
- Private paths exclusively in kouka-private; denylist CI enforces.
