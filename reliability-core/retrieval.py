"""Public hybrid retrieval (Handoff 2.1, ADR-007).

Fusion method (ADR-007): weighted RRF, k=60, weights BM25=0.4 / dense=0.6.
Pure RRF and weighted-score blend rejected (see ADR-007).

In-memory index only; public fixtures / tests. Private corpus stays in kouka-private.
Dense is a deterministic stub (token overlap) until Week 4 freeze — not semantic embeddings yet.
Index build is deterministic given fixed passages and seed-free scoring.
"""
from __future__ import annotations

import math
import re
from collections import Counter
from pathlib import Path
from typing import Any

import hashlib

def compute_retriever_config_hash(config_path: Path | str = "docs/retriever_config.yaml") -> str:
    """Handoff 2.2 stub: SHA-256 of the canonical config file.

    Rebuild of the same file reproduces the hash. Embedding model revision and
    index-build hash will be folded in at Week 4 freeze (see ADR-006).
    """
    path = Path(config_path)
    if not path.exists():
        return "missing"
    return hashlib.sha256(path.read_bytes()).hexdigest()


_TOKEN = re.compile(r"[a-z0-9]+", re.I)
RRF_K = 60


def _tokens(text: str) -> list[str]:
    return _TOKEN.findall(text.lower())


class HybridRetriever:
    """Hybrid retriever for public fixtures and tests.

    ADR-007: BM25 and dense-stub scores are ranked independently, then fused via
    weighted RRF: score = bm25_weight / (RRF_K + bm25_rank) + dense_weight / (RRF_K + dense_rank).
    Ranks are 1-based. Deterministic.
    """

    def __init__(
        self,
        passages: list[dict[str, Any]] | None = None,
        bm25_weight: float = 0.4,
        dense_weight: float = 0.6,
        top_k: int = 8,
        rrf_k: int = RRF_K,
    ) -> None:
        self.bm25_weight = bm25_weight
        self.dense_weight = dense_weight
        self.top_k = top_k
        self.rrf_k = rrf_k
        self.passages: list[dict[str, Any]] = passages or []
        self._tf: list[Counter[str]] = []
        self._df: Counter[str] = Counter()
        self._avgdl = 0.0
        if self.passages:
            self._index()

    def _index(self) -> None:
        self._tf = []
        self._df = Counter()
        total_len = 0
        for p in self.passages:
            toks = _tokens(p.get("text", "") + " " + p.get("id", ""))
            tf = Counter(toks)
            self._tf.append(tf)
            for t in tf:
                self._df[t] += 1
            total_len += len(toks)
        self._avgdl = total_len / max(1, len(self.passages))

    def add(self, passages: list[dict[str, Any]]) -> None:
        self.passages.extend(passages)
        self._index()

    def _bm25(self, q_tokens: list[str], idx: int) -> float:
        # Simplified BM25 (k1=1.5, b=0.75)
        k1, b = 1.5, 0.75
        score = 0.0
        tf = self._tf[idx]
        dl = sum(tf.values()) or 1
        n = len(self.passages) or 1
        for t in q_tokens:
            if t not in tf:
                continue
            idf = math.log((n - self._df[t] + 0.5) / (self._df[t] + 0.5) + 1.0)
            num = tf[t] * (k1 + 1)
            den = tf[t] + k1 * (1 - b + b * dl / (self._avgdl or 1))
            score += idf * num / den
        return score

    def _dense_stub(self, q_tokens: list[str], idx: int) -> float:
        # Deterministic token-overlap proxy for dense until real embeddings land
        tf = self._tf[idx]
        inter = sum(min(tf[t], q_tokens.count(t)) for t in set(q_tokens))
        return inter / max(1, len(set(q_tokens)))

    def retrieve(self, query: str, top_k: int | None = None) -> list[dict[str, Any]]:
        if not self.passages:
            return []
        k = top_k or self.top_k
        q_tokens = _tokens(query)
        n = len(self.passages)

        bm_scores = [(self._bm25(q_tokens, i), i) for i in range(n)]
        de_scores = [(self._dense_stub(q_tokens, i), i) for i in range(n)]
        bm_scores.sort(key=lambda x: x[0], reverse=True)
        de_scores.sort(key=lambda x: x[0], reverse=True)

        bm_rank = {idx: rank for rank, (_, idx) in enumerate(bm_scores, 1)}
        de_rank = {idx: rank for rank, (_, idx) in enumerate(de_scores, 1)}

        fused: list[tuple[float, int]] = []
        for i in range(n):
            rrf = (
                self.bm25_weight / (self.rrf_k + bm_rank[i])
                + self.dense_weight / (self.rrf_k + de_rank[i])
            )
            fused.append((rrf, i))
        fused.sort(key=lambda x: x[0], reverse=True)

        out: list[dict[str, Any]] = []
        for score, i in fused[:k]:
            p = dict(self.passages[i])
            p["score"] = float(score)
            out.append(p)
        return out


def retrieve(query: str, top_k: int = 8) -> list[dict[str, Any]]:
    """Module-level stub. Raises until an index is supplied via HybridRetriever.

    Public fixtures use HybridRetriever(...).retrieve directly.
    """
    raise NotImplementedError(
        "Construct HybridRetriever with passages. Private index lives in kouka-private."
    )


def compute_retriever_config_hash(config_path: str | Path | None = None) -> str:
    """Compute SHA-256 of the canonical retriever config (Handoff 2.2).

    Until Week 4 freeze this is a skeleton that hashes the public stub yaml
    or an empty string if missing. Deterministic.
    """
    import hashlib

    if config_path is None:
        config_path = Path(__file__).resolve().parents[1] / "docs" / "retriever_config.yaml"
    p = Path(config_path)
    content = p.read_bytes() if p.exists() else b""
    return hashlib.sha256(content).hexdigest()
