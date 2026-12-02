# PREREGISTRATION (template — Week 3)

**Status**: TEMPLATE. Must be completed and signed before any baseline call.

## Conditions
- C1 (closed-book)
- C2 (retrieval, headline)
- S (strong baseline — retrieval-augmented incumbent)
- Ablation ladder A0–A3 (to be filled)

## Prompt hashes
- Kouka generate: TBD
- Kouka verify: TBD
- Kouka abstain: TBD
- Baseline S: TBD
- Judges: TBD

## Sampling policy
- Runs per item: 4 (run 0 temperature 0 where supported; runs 1–3 temperature 0.7 or provider equivalent)
- Seeds: recorded in RUN_RECORD.md
- Reasoning models: verify temperature support at Week 4 Day 1; fix effort / use distinct seeds if unsupported

## Judge model
- Primary: third-family (outside OpenAI / Anthropic / Qwen) — TBD
- Second judge (subsample): TBD
- If third-family unavailable: document and downgrade affected metrics to low-confidence

## Metric definitions
Source of truth: `docs/metrics.yaml` (generated into METHODOLOGY.md and harness/metrics/*).

## Predictions P1–P4
(Founder + lead co-write; founder review by Wednesday of Week 2)

- P1: TBD
- P2: TBD
- P3: TBD
- P4: TBD

## ZDR fallback (if triggered)
If neither OpenAI nor Anthropic offers ZDR at first baseline call:
- C2 headline comparison becomes Kouka vs. baseline S (self-hosted, ZDR-by-construction)
- Incumbents reported as "no-ZDR diagnostic — contaminated on public corpora, not used as primary comparison"
- This downgrade is recorded here before the first baseline call and is not edited after.
