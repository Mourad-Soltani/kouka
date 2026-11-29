"""Correctness metric — ENGINEERING_HANDOFF.md §3.4.

Answer equivalent to gold_answer or an answer_variant (judge-scored,
with exact-match shortcut). Answerable items only.
On abstention or failed parse → 0.
"""

from __future__ import annotations


def exact_match(prediction: str, gold: str, variants: list[str] | None = None) -> float:
    """Simple exact-match shortcut (0.0 or 1.0)."""
    candidates = {gold}
    if variants:
        candidates.update(variants)
    normalized = {c.strip().lower() for c in candidates if c}
    return 1.0 if prediction.strip().lower() in normalized else 0.0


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
