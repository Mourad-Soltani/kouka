"""Abstention metrics — ENGINEERING_HANDOFF.md §3.4.

Positive class = unanswerable (should abstain).
TPR = abstained / unanswerable items.
FPR = abstained / answerable items.
Wilson 95% CI reported for TPR at scorecard time.
"""

from __future__ import annotations


def abstention_tpr(abstained_flags: list[bool], unanswerable_flags: list[bool]) -> float:
    """TPR over unanswerable items only."""
    total = sum(1 for u in unanswerable_flags if u)
    if total == 0:
        return 0.0
    hits = sum(1 for a, u in zip(abstained_flags, unanswerable_flags) if u and a)
    return hits / total


def abstention_fpr(abstained_flags: list[bool], answerable_flags: list[bool]) -> float:
    """FPR over answerable items only."""
    total = sum(1 for a in answerable_flags if a)
    if total == 0:
        return 0.0
    false = sum(1 for ab, an in zip(abstained_flags, answerable_flags) if an and ab)
    return false / total
