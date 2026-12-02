# Kouka Methodology

Generated from `docs/metrics.yaml` (do not edit by hand).
Source of truth for ENGINEERING_HANDOFF.md §3.4.

Version: 1.0

## Metrics

### Correctness (`correctness`)

- **Scope**: answerable
- **Definition**: answer equivalent to gold_answer or an answer_variant (judge-scored, with exact-match shortcut). Answerable items only.

### Citation (`citation`)

- **Scope**: all
- **Definition**: precision = correct cited source_ids / all cited source_ids (correct = in acceptable_citations); recall = required_citations cited / required_citations. Programmatic, no judge. Claim-to-source mapping is judge-scored and secondary.

### Faithfulness (`faithfulness`)

- **Scope**: c2
- **Definition**: RAGAS faithfulness against retrieved passages (C2 only).

### FActScore (`factscore`)

- **Scope**: all
- **Definition**: atomic-claim support against the corpus, splitter version pinned.

### Abstention (`abstention`)

- **Scope**: all
- **Definition**: positive class = unanswerable (should abstain). TPR = abstained / unanswerable items. FPR = abstained / answerable items. Wilson 95% CI reported for TPR.

### Cost (`cost`)

- **Scope**: aggregate
- **Definition**: fully loaded cost per 1K queries. API price table with effective date; GPUs amortized at stated utilization; retrieval and every verifier call included.

### Latency (`latency`)

- **Scope**: aggregate
- **Definition**: end-to-end p50 and p95 per query, warm model, concurrency 1, hardware recorded.

## Row scoring

On answerable items, an abstention or failed parse scores 0 on correctness, citation precision and citation recall.
On unanswerable items only abstention is scored; a non-abstaining response is a miss.
A failed parse (after the single repair pass) counts as not abstained.
