"""Public retrieval interface (stub).

Week 4 will implement hybrid BM25 + dense RRF per ENGINEERING_HANDOFF Sec.Week 4.
No private corpus or model weights in this module.
"""

from __future__ import annotations

from typing import Any


def retrieve(query: str, top_k: int = 8) -> list[dict[str, Any]]:
    """Return ranked passages for *query*.

    Raises NotImplementedError until the Week 4 hybrid retriever lands.
    """
    raise NotImplementedError("Week 4: hybrid BM25 + dense per Handoff Sec.Week 4")
