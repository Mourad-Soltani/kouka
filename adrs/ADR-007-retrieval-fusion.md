# ADR-007: Retrieval fusion method

**Status:** Accepted  
**Date:** 2026-12-06  
**Deciders:** Engineer (implementation); founder binding via this commit

## Context
Handoff 2.1 specifies hybrid BM25 (0.4) + dense (0.6) and reciprocal rank fusion (k=60). Prior implementation used a weighted raw-score blend, then switched to weighted RRF without a recorded decision. Ambiguity between pure RRF, weighted-score blend, and weighted RRF must be closed before freeze.

## Decision
**Weighted RRF**, k=60, weights BM25=0.4 / dense=0.6.

Formula (1-based ranks):
`score = 0.4 / (60 + bm25_rank) + 0.6 / (60 + dense_rank)`

### Rejected alternatives (one-line each)
- **Pure RRF (equal weights):** drops the handoff-mandated 0.4/0.6 blend and would re-open the RRF-weights ambiguity fixed in v2.
- **Weighted-score blend (linear combination of raw BM25/dense scores):** scale-sensitive across methods; ranks are not comparable; rejected in favor of rank-space fusion.

## Consequences
- `reliability-core/retrieval.py` implements and documents this method; docstring cites ADR-007.
- `docs/retriever_config.yaml` pins `fusion: weighted_rrf`, `k: 60`, weights, `config_sha256: null` until Week 4 freeze (ADR-006).
- Dense remains a deterministic token-overlap stub until real embeddings are pinned at Week 4.
