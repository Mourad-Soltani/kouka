"""Judge adapters (third-family primary, fourth-family secondary) — Handoff 2.5.

Stubs return schema-valid ModelResponse. Real judges under ZDR or self-hosted.
Used only for secondary metrics (claim-to-source, answer equivalence).
"""
from __future__ import annotations

import hashlib
import time

from .base import ModelResponse


class JudgeAdapter:
    """Base judge. Subclasses set family label."""

    family: str = "judge"

    def __init__(self, model: str = "stub-judge", stub: bool = True) -> None:
        self.model = model
        self.stub = stub

    def generate(self, question: str, passages: list[str] | None = None) -> ModelResponse:
        passages = passages or []
        start = time.perf_counter()
        label = "SUPPORTED" if self.stub else "UNKNOWN"
        raw = f"[STUB-JUDGE-{self.family}] {label}"
        latency = (time.perf_counter() - start) * 1000
        return ModelResponse(
            text=label,
            answer_json={"label": label, "confidence": 0.9},
            raw_text=raw,
            raw_sha256=hashlib.sha256(raw.encode()).hexdigest(),
            model_snapshot=f"{self.model}-stub",
            params={"temperature": 0.0, "stub": True, "family": self.family},
            tokens_in=len(question.split()) + sum(len(p.split()) for p in passages),
            tokens_out=1,
            latency_ms=latency,
            cost_usd=0.0,
            parse_status="ok",
            retries=0,
        )


class PrimaryJudgeAdapter(JudgeAdapter):
    """Third-family primary judge (outside GPT/Claude/Qwen)."""

    family = "primary-third"


class SecondaryJudgeAdapter(JudgeAdapter):
    """Fourth-family second judge."""

    family = "secondary-fourth"
