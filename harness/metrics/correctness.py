"""Correctness metric — ENGINEERING_HANDOFF.md §3.4.

answer equivalent to gold_answer or an answer_variant (judge-scored, with exact-match shortcut). Answerable items only.
"""
from __future__ import annotations


def exact_match(prediction: str, gold: str, variants: list[str] | None = None) -> float:
    """Simple exact-match shortcut (0.0 or 1.0).

    Empty strings after strip match only if both sides are empty.
    """
    pred = (prediction or "").strip().lower()
    candidates = {gold or ""}
    if variants:
        candidates.update(v or "" for v in variants)
    normalized = {(c or "").strip().lower() for c in candidates}
    return 1.0 if pred in normalized else 0.0


def correctness_score(
    prediction: str,
    gold_answer: str | None,
    answer_variants: list[str] | None = None,
    abstained: bool = False,
    parse_status: str = "ok",
) -> float:
    if abstained or parse_status != "ok" or gold_answer is None:
        return 0.0
    return exact_match(prediction, gold_answer, answer_variants)
