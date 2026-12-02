"""Anthropic adapter (E6 ZDR path).

Stub by default. Baseline mode requires ZDR configuration.
"""
from __future__ import annotations

import hashlib
import os
import time

from .base import ModelResponse
from .openai_adapter import NotConfiguredForBaseline


class AnthropicAdapter:
    ZDR_HEADER = "anthropic-data-retention"
    ZDR_VALUE = "zero"

    def __init__(
        self,
        model: str = "claude-3-5-sonnet-20241022",
        stub: bool = True,
        mode: str = "smoke",
        require_zdr: bool = False,
    ) -> None:
        self.model = model
        self.stub = stub or not os.getenv("ANTHROPIC_API_KEY")
        self.mode = mode
        self.require_zdr = require_zdr or mode == "baseline"
        self._zdr_configured = bool(os.getenv("ANTHROPIC_ZDR_ENABLED", "").lower() in ("1", "true", "yes"))
        self.client = None

        if self.require_zdr and not self.stub and not self._zdr_configured:
            raise NotConfiguredForBaseline(
                "Anthropic adapter: ZDR not configured. Set ANTHROPIC_ZDR_ENABLED=true after "
                "enterprise ZDR agreement, or use --mode=smoke. Fallback: C2 headline becomes "
                "Kouka vs baseline S. See scorecard/PREREGISTRATION.md."
            )

        if not self.stub:
            try:
                import anthropic  # type: ignore
                self.client = anthropic.Anthropic()
            except Exception:
                self.stub = True

    def generate(self, question: str, passages: list[str] | None = None) -> ModelResponse:
        passages = passages or []
        start = time.perf_counter()
        if self.stub:
            answer = "Paris" if "capital" in question.lower() or "france" in question.lower() else "stub-answer"
            raw = f"[STUB-ANTHROPIC] {answer}"
            latency = (time.perf_counter() - start) * 1000
            return ModelResponse(
                text=answer,
                answer_json={"answer": answer, "citations": []},
                raw_text=raw,
                raw_sha256=hashlib.sha256(raw.encode()).hexdigest(),
                model_snapshot=f"{self.model}-stub",
                params={"temperature": 0.0, "stub": True, "zdr": self._zdr_configured},
                tokens_in=len(question.split()) + sum(len(p.split()) for p in passages),
                tokens_out=len(answer.split()),
                latency_ms=latency,
                cost_usd=0.0,
                parse_status="ok",
                retries=0,
            )
        # Real path left for Week 3+ once ZDR confirmed
        raise NotImplementedError("Live Anthropic path requires ZDR enterprise agreement")
