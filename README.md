# Kouka

**Evidence Engine** for certified AI reliability scorecards (financial-services grade).

This is the public repository. Private artifacts (private_gold, calibration, prompts, LoRA, seals, corpus) live in the companion private repo `kouka-private`.

## Canonical document
See [ENGINEERING_HANDOFF.md](./ENGINEERING_HANDOFF.md) - Kouka Engineering Handoff v2 (Sprint 0 through Sprint 4).

Sprint 0 is a 12-week pre-registered, sealed, independently certifiable scorecard process.

## Structure (public)
- harness/ - runner, adapters, metrics, parse
- evalset/ - schema, public_dev.jsonl, VALIDATION.md, corpus_manifest
- reliability-core/ - public interfaces only
- scorecard/ - PREREGISTRATION, FROZEN, repro package
- partners/
- scripts/
- docs/metrics.yaml (source of truth for metric definitions)

Private paths are blocked by pre-commit + CI denylist.

## Getting started

```bash
# Harness / eval only (default - no CUDA)
pip install -e .
# or with test tools:
pip install -e ".[dev]"

# Training / reliability-core (CUDA + vLLM required)
pip install -e ".[train]"
```

```bash
make setup
python -m harness.runner --evalset=placeholder --models=m1 --condition=c2  # writes baselines/results/smoke/scores.json
make test   # coverage ratchet on harness/
```

Week 1 starts with scaffold, corpus freeze, and expert contracts.
