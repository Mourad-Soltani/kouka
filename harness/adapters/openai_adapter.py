"""OpenAI adapter (Week 1 smoke / 1.12).

Supports a deterministic stub path when OPENAI_API_KEY is unset or
--stub is implied by the runner for placeholder items. Real calls
only when key is present and not forced to stub.
"""
from __future__ import annotations

import hashlib
import os
import time
from typing import Any

from .base import ModelResponse


class OpenAIAdapter:
    """Minimal OpenAI-compatible adapter. Stub by default for smoke tests."""

    def __init__(self, model: str = "gpt-4o-mini", stub: bool = True) -> None:
        self.model = model
        self.stub = stub or not os.getenv("OPENAI_API_KEY")
        self.client = None
        if not self.stub:
            try:
                from openai import OpenAI  # type: ignore
                self.client = OpenAI()
            except Exception:
                self.stub = True

    def generate(self, question: str, passages: list[str] | None = None) -> ModelResponse:
        passages = passages or []
        start = time.perf_counter()
        if self.stub:
            # Deterministic stub answer for smoke / placeholder items
            answer = "Paris" if "capital" in question.lower() or "france" in question.lower() else "stub-answer"
            raw = f"[STUB] {answer}"
            latency = (time.perf_counter() - start) * 1000
            return ModelResponse(
                text=answer,
                answer_json={"answer": answer, "citations": []},
                raw_text=raw,
                raw_sha256=hashlib.sha256(raw.encode()).hexdigest(),
                model_snapshot=f"{self.model}-stub",
                params={"temperature": 0.0, "stub": True},
                tokens_in=len(question.split()) + sum(len(p.split()) for p in passages),
                tokens_out=len(answer.split()),
                latency_ms=latency,
                cost_usd=0.0,
                parse_status="ok",
                retries=0,
            )

        # Real path (only if key present)
        assert self.client is not None
        messages = [
            {"role": "system", "content": "Answer the question. Cite sources if passages provided."},
            {"role": "user", "content": question + ("\n\nPassages:\n" + "\n".join(passages) if passages else "")},
        ]
        resp = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=0.0,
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
            params={"temperature": 0.0},
            tokens_in=usage.prompt_tokens if usage else None,
            tokens_out=usage.completion_tokens if usage else None,
            latency_ms=latency,
            cost_usd=0.0,  # filled by cost table later
            parse_status="ok",
            retries=0,
        )
