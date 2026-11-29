# Kouka

Kouka Engineering Handoff — Sprint 0 through Revenue (v2).

**Evidence Engine** that produces a certified scorecard to reprice from $0–$5M to $10M–$20M.

## What this is
Execution spec for building the reliability core, gold-set, baselines, sealed scorecard, and path to revenue.

See `ENGINEERING_HANDOFF.md` for the full week-by-week implementation plan.

## Repo structure
See ENGINEERING_HANDOFF.md §Repo structure.

## Private paths (gitignored)
- evalset/private_gold.jsonl
- evalset/calibration.jsonl
- reliability-core/prompts/
- reliability-core/config.yaml
- reliability-core/finetune/
- evalset/corpus/

## Getting started
```bash
make setup
python -m harness.runner --evalset=public_dev --models=gpt5 --condition=c1
```

Sprint 0 starts with scaffold in Week 1.
