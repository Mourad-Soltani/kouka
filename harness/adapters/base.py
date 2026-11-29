"""ModelAdapter interface and response schema — aligned with ENGINEERING_HANDOFF.md §3.3 / Week 1."""
from __future__ import annotations

from typing import Any, Protocol

from pydantic import BaseModel, Field


class ModelResponse(BaseModel):
    """Full response envelope returned by every adapter."""

    text: str = Field(description="Primary answer text (or abstention message)")
    answer_json: dict[str, Any] | None = None
    raw_text: str | None = None
    raw_sha256: str | None = None
    model_snapshot: str | None = None
    params: dict[str, Any] = Field(default_factory=dict)
    tokens_in: int | None = None
    tokens_out: int | None = None
    latency_ms: float | None = None
    cost_usd: float | None = None
    parse_status: str = "ok"
    retries: int = 0
    raw: Any = None  # legacy / debug


class ModelAdapter(Protocol):
    def generate(self, question: str, passages: list[str]) -> ModelResponse:
        """Generate an answer given a question and (for C2) retrieved passages."""
        ...
