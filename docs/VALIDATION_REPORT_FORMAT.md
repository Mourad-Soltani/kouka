# Validation Report Format (G1–G8)

Engineer validation of gold items produces reports that contain **only item IDs and rule codes**.  
No question text, answers, citations content, or private_gold prose may appear in public or engineer-visible logs.

## Output schema (JSON)

```json
{
  "report_date": "YYYY-MM-DD",
  "split": "public_dev|calibration|private_gold",
  "items_checked": 0,
  "gates": {
    "G1_counts": {"status": "pass|fail", "details": "expected vs actual counts by answerable/unanswerable/difficulty"},
    "G2_schema": {"status": "pass|fail", "failures": [{"id": "item-id", "code": "SCHEMA_INVALID|REQUIRED_NOT_SUBSET|..."}]},
    "G3_difficulty": {"status": "pass|fail", "distribution": {"easy": 0, "medium": 0, "hard": 0}},
    "G4_agreement": {"status": "pending|pass|fail", "note": "computed only after cross-annotation; engineer sees aggregate only"},
    "G5_rejection": {"status": "pass|fail", "rejected_ids": ["id"], "rate": 0.0},
    "G6_citations": {"status": "pass|fail", "failures": [{"id": "item-id", "code": "CITATION_UNRESOLVED|NOT_EVAL_ELIGIBLE"}]},
    "G7_near_dup": {"status": "pass|fail", "flags": [{"id_a": "...", "id_b": "...", "code": "NEAR_DUP_FLAG|NEAR_DUP_CROSS_SPLIT", "score": 0.0}]},
    "G8_disclosure": {"status": "pass|fail", "missing_drafted_by": ["id"]}
  },
  "summary_codes": ["G2_FAIL", "G7_FLAG", ...]
}
```

## Rule codes (stable)

| Code | Meaning |
|------|---------|
| SCHEMA_INVALID | Item fails schema.json |
| REQUIRED_NOT_SUBSET | required_citations not subset of acceptable_citations |
| CITATION_UNRESOLVED | Citation does not resolve in anchor_map |
| NOT_EVAL_ELIGIBLE | Citation points to non-eval_eligible doc |
| NEAR_DUP_FLAG | Near-duplicate within split (Jaccard ≥ 0.75 or cosine ≥ 0.90) |
| NEAR_DUP_CROSS_SPLIT | Near-duplicate across splits |
| MISSING_DRAFTED_BY | drafted_by field empty |
| UNANSWERABLE_HAS_REQUIRED | Unanswerable item has non-empty required_citations |
| ID_DUPLICATE | Non-unique item id |

## Process

1. Run `scripts/validate_evalset.py` (or private equivalent).
2. Emit the JSON report above (IDs + codes only).
3. Human experts resolve flagged items; engineer re-validates the same way.
4. Report is committed to private repo under `validation_reports/` (or equivalent) and summarized by counts only in public PROGRESS.md.

This format is binding for all engineer validation runs.  
Any tool that prints item text is a bug.