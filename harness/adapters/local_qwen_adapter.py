"""Local Qwen adapter via vLLM (Handoff 2.5).

Stub by default for CI / smoke. Real path requires vLLM and a pinned Qwen snapshot.
Never used on private_gold outside sealed run.
"""
from __future__ import annotations

import hashlib
import os
import time

from .base import ModelResponse


class LocalQwenAdapter:
    """vLLM-backed Qwen adapter. Stub when vLLM unavailable or no model path."""

    def __init__(
        self,
        model: str = "Qwen/Qwen2.5-32B-Instruct",
        stub: bool = True,
        mode: str = "smoke",
    ) -> None:
        self.model = model
        self.stub = stub or not os.getenv("VLLM_MODEL_PATH")
        self.mode = mode
        self.engine = None

        if not self.stub:
            try:
                # Real path would load vLLM LLM(model=..., ...)
                # Left as stub for Week 2; full wiring in Week 4+
                self.stub = True  # force stub until GPU env confirmed
            except Exception:
                self.stub = True

    def generate(self, question: str, passages: list[str] | None = None) -> ModelResponse:
        passages = passages or []
        start = time.perf_counter()
        if self.stub:
            answer = "stub-qwen-answer"
            raw = f"[STUB-QWEN] {answer}"
            latency = (time.perf_counter() - start) * 1000
            return ModelResponse(
                text=answer,
                answer_json={"answer": answer, "citations": []},
                raw_text=raw,
                raw_sha256=hashlib.sha256(raw.encode()).hexdigest(),
                model_snapshot=f"{self.model}-stub",
                params={"temperature": 0.0, "stub": True, "backend": "vllm"},
                tokens_in=len(question.split()) + sum(len(p.split()) for p in passages),
                tokens_out=len(answer.split()),
                latency_ms=latency,
                cost_usd=0.0,
                parse_status="ok",
                retries=0,
            )
        # Real generation would go here
        raise NotImplementedError("Real vLLM path not yet wired")
