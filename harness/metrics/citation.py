"""Citation metric — ENGINEERING_HANDOFF.md §3.4 / docs/metrics.yaml.

precision = correct cited source_ids / all cited source_ids
  (correct = in acceptable_citations)
recall = required_citations cited / required_citations

Programmatic, no judge. Claim-to-source mapping is judge-scored and secondary.

Row scoring (metrics.yaml):
  On answerable items, an abstention or failed parse scores 0 on citation
  precision and citation recall.
"""
from __future__ import annotations

from typing import Any


def citation_precision(
    model_citations: list[str],
    acceptable_citations: list[str],
    *,
    abstained: bool = False,
    answerable: bool = True,
) -> float:
    """Precision of model citations against acceptable set.

    If answerable and abstained, returns 0.0 (row-scoring rule).
    Empty model_citations → 0.0 (nothing correct cited).
    """
    if answerable and abstained:
        return 0.0
    if not model_citations:
        return 0.0
    acceptable = set(acceptable_citations)
    correct = sum(1 for c in model_citations if c in acceptable)
    return correct / len(model_citations)


def citation_recall(
    model_citations: list[str],
    required_citations: list[str],
    *,
    abstained: bool = False,
    answerable: bool = True,
) -> float:
    """Recall of required citations in model output.

    If answerable and abstained, returns 0.0 (row-scoring rule).
    Nothing required → 1.0.
    """
    if answerable and abstained:
        return 0.0
    if not required_citations:
        return 1.0
    cited = set(model_citations)
    hit = sum(1 for r in required_citations if r in cited)
    return hit / len(required_citations)


def claim_source_mapping_score(
    claim_to_source: dict[str, str | None],
    acceptable_citations: list[str],
) -> float:
    """Secondary judge-scored metric: fraction of claims mapped to an acceptable source.

    claim_to_source: claim_id -> source_id or None if unmapped / wrong.
    Pure helper for tests and future judge integration; not used in sealed
    programmatic scoring path.
    """
    if not claim_to_source:
        return 0.0
    acceptable = set(acceptable_citations)
    ok = sum(1 for src in claim_to_source.values() if src is not None and src in acceptable)
    return ok / len(claim_to_source)


def score_citation_row(
    model_citations: list[str],
    required_citations: list[str],
    acceptable_citations: list[str],
    *,
    abstained: bool = False,
    answerable: bool = True,
    parse_failed: bool = False,
) -> dict[str, float]:
    """Convenience: apply row-scoring rules and return precision + recall."""
    treated_as_abstain = abstained or parse_failed
    return {
        "precision": citation_precision(
            model_citations,
            acceptable_citations,
            abstained=treated_as_abstain,
            answerable=answerable,
        ),
        "recall": citation_recall(
            model_citations,
            required_citations,
            abstained=treated_as_abstain,
            answerable=answerable,
        ),
    }
