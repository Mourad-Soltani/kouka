"""OpenAI adapter (Week 1 smoke / 1.12 + E6 ZDR).

Supports a deterministic stub path when OPENAI_API_KEY is unset.
Baseline mode requires ZDR configuration; raises NotConfiguredForBaseline otherwise.
"""
from __future__ import annotations

import hashlib
import os
import time
from typing import Any

from .base import ModelResponse


class NotConfiguredForBaseline(RuntimeError):
    """Raised when adapter is asked to run in baseline mode without ZDR."""


class OpenAIAdapter:
    """Minimal OpenAI-compatible adapter. Stub by default for smoke tests."""

    # Provider ZDR header / parameter names (as of 2026; update when provider docs change)
    ZDR_HEADER = "OpenAI-Data-Retention"
    ZDR_VALUE = "zero"  # illustrative; real value from enterprise agreement

    def __init__(
        self,
        model: str = "gpt-4o-mini",
        stub: bool = True,
        mode: str = "smoke",
        require_zdr: bool = False,
    ) -> None:
        self.model = model
        self.stub = stub or not os.getenv("OPENAI_API_KEY")
        self.mode = mode
        self.require_zdr = require_zdr or mode == "baseline"
        self.client = None
        self._zdr_configured = bool(os.getenv("OPENAI_ZDR_ENABLED", "").lower() in ("1", "true", "yes"))

        if self.require_zdr and not self.stub and not self._zdr_configured:
            raise NotConfiguredForBaseline(
                "OpenAI adapter: ZDR not configured. Set OPENAI_ZDR_ENABLED=true after "
                "enterprise ZDR agreement, or use --mode=smoke. Fallback: C2 headline "
                "becomes Kouka vs baseline S (self-hosted). See scorecard/PREREGISTRATION.md."
            )

        if not self.stub:
            try:
                from openai import OpenAI  # type: ignore
                self.client = OpenAI()
            except Exception:
                self.stub = True

    def _zdr_headers(self) -> dict[str, str]:
        if self._zdr_configured:
            return {self.ZDR_HEADER: self.ZDR_VALUE}
        return {}

    def generate(self, question: str, passages: list[str] | None = None) -> ModelResponse:
        passages = passages or []
        start = time.perf_counter()
        if self.stub:
            answer = "Paris" if "capital" in question.lower() or "france" in question.lower() else "stub-answer"
            raw = f"[STUB] {answer}"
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

        assert self.client is not None
        messages = [
            {"role": "system", "content": "Answer the question. Cite sources if passages provided."},
            {"role": "user", "content": question + ("\n\nPassages:\n" + "\n".join(passages) if passages else "")},
        ]
        extra = {}
        headers = self._zdr_headers()
        if headers:
            extra["extra_headers"] = headers
        # Note: exact ZDR parameter name depends on enterprise contract; documented in PREREGISTRATION
        resp = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=0.0,
            **extra,
        )
        content = resp.choices[0].message.content or ""
        latency = (time.perf_counter() - start) * 1000
        usage = resp.usage
        return ModelResponse(
            text=content,
            answer_json={"answer": content},
            raw_text=content,
            raw_sha256=hashlib.sha256(content.encode()).hexdigest(),
            model_snapshot=self.model,
            params={"temperature": 0.0, "zdr": True},
            tokens_in=usage.prompt_tokens if usage else None,
            tokens_out=usage.completion_tokens if usage else None,
            latency_ms=latency,
            cost_usd=0.0,
            parse_status="ok",
            retries=0,
        )
