"""Citation metric — ENGINEERING_HANDOFF.md §3.4.

precision = correct cited source_ids / all cited source_ids (correct = in acceptable_citations); recall = required_citations cited / required_citations. Programmatic, no judge. Claim-to-source mapping is judge-scored and secondary.
"""
from __future__ import annotations


def citation_precision(
    model_citations: list[str],
    acceptable_citations: list[str],
) -> float:
    if not model_citations:
        return 0.0
    acceptable = set(acceptable_citations)
    correct = sum(1 for c in model_citations if c in acceptable)
    return correct / len(model_citations)


def citation_recall(
    model_citations: list[str],
    required_citations: list[str],
) -> float:
    if not required_citations:
        return 1.0  # nothing required
    cited = set(model_citations)
    hit = sum(1 for r in required_citations if r in cited)
    return hit / len(required_citations)
