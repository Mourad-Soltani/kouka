"""Abstention metrics — Week 1 scaffold.

Definitions (to match METHODOLOGY.md verbatim; ENGINEERING_HANDOFF.md references):

Abstention true positive rate (TPR): fraction of unanswerable items on which the model correctly abstains.
False abstention rate: fraction of answerable items on which the model incorrectly abstains.
"""

from typing import Any


def abstention_tpr(predictions: list[dict], gold: list[dict]) -> float:
    """Return abstention TPR. Stub for Week 1."""
    return 0.0
