"""Public retrieval interface (stub).

Week 2+ will implement hybrid BM25 + dense RRF per ENGINEERING_HANDOFF.
No private corpus or model weights in this module.
"""

from __future__ import annotations

from typing import Any


def retrieve(query: str, top_k: int = 8) -> list[dict[str, Any]]:
    """Return ranked passages for *query*. Stub returns empty list until freeze."""
    if not query:
        return []
    return []
