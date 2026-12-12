# Evaluation Set Validation Log

Template for Week 2 gold-set construction and inter-annotator agreement.

## Agreement Table

| Annotator pair | Answer equivalence | Citation agreement | Answerability agreement | Kappa (κ) |
|----------------|--------------------|--------------------|-------------------------|-----------|
| Expert1 / Expert2 | — | — | — | — |

Target thresholds (ENGINEERING_HANDOFF.md Week 2):
- Answer equivalence ≥ 85%
- Citation agreement ≥ 80%
- Answerability agreement ≥ 90%
- κ ≥ 0.75

## Rejection Log

| Item ID | Reason | Date | Annotator |
|---------|--------|------|-----------|
| — | — | — | — |

Rejection rate target: ≤ 15%, all logged.

## Notes

- Schema validation: five-item sample (`evalset/five_item_sample.jsonl`) added 2026-12-06 matching rubric draft worked examples; run `python scripts/validate_evalset.py` to confirm (scaffold citations, no real anchor_map yet).
- Citation resolution check: pending real corpus anchors.
- Stratification (public_dev): pending.

This file is a Week 1 template. Full entries added during Week 2 gold-set work.
## Near-duplicate status (2026-12-12)

Public_dev sample (120 items in five_item_sample.jsonl) has no exact (sim=1.00) within-split duplicates after resolution on 2026-12-11.

Remaining flags from `python scripts/validate_evalset.py`:
- NEAR_DUP_FLAG: 38 (mostly Jaccard 0.75–0.89)
- NEAR_DUP_CROSS_SPLIT: 2 (placeholders ph-001 / placeholder-easy-001 matching a public sample item; expected, placeholders excluded from real splits)

High-similarity within-split pairs are predominantly chemistry symbol / element patterns and geography capital/country patterns. These are acceptable for the public_dev lexical proxy (Jaccard + BoW-cosine stub). Embedding cosine (pinned to sentence-transformers/all-MiniLM-L6-v2) is now available in validate_evalset.py; BoW remains the fallback when the model is not loaded.

No action required for public sample. Private gold near-dup checks will use the same tooling once items exist (engineer sees IDs/codes only).
