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