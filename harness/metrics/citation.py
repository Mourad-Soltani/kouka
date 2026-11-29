"""Citation metrics — Week 1 scaffold.

Definitions (to match METHODOLOGY.md verbatim once written; see ENGINEERING_HANDOFF.md Week 3 §2):

Citation precision: fraction of model-cited spans that are correct supporting evidence.
Citation recall: fraction of required_citations that are covered by the model output.
Mapping: alignment between model citations and gold required_citations.
"""

from typing import Any


def citation_precision(model_citations: list[str], gold_required: list[str], corpus: Any = None) -> float:
    """Return citation precision (0.0–1.0). Stub for Week 1."""
    return 0.0


def citation_recall(model_citations: list[str], gold_required: list[str]) -> float:
    """Return citation recall (0.0–1.0). Stub for Week 1."""
    return 0.0
