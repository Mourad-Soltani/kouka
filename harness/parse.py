"""JSON parse with fence-strip and one repair pass (Handoff 2.4).

parse_status: "ok" | "repaired" | "failed"
"""
from __future__ import annotations

import json
import re
from typing import Any


def _strip_fences(text: str) -> str:
    text = text.strip()
    # Repeatedly strip outer markdown fences (handles nested)
    while True:
        stripped = re.sub(r"^```(?:json)?\s*", "", text, flags=re.IGNORECASE)
        stripped = re.sub(r"\s*```\s*$", "", stripped)
        if stripped == text:
            break
        text = stripped.strip()
    return text


def _repair(text: str) -> str | None:
    """Single conservative repair: trailing commas, brace balance, single-quote conversion."""
    text = text.strip()
    # Remove trailing commas before } or ]
    text = re.sub(r",(\s*[}\]])", r"\1", text)
    # Convert single-quoted strings to double only when no double quotes present
    if "'" in text and '"' not in text:
        text = text.replace("'", '"')
    # Try to close unclosed object if ends mid-way (very limited)
    if text.count("{") > text.count("}"):
        text += "}" * (text.count("{") - text.count("}"))
    if text.count("[") > text.count("]"):
        text += "]" * (text.count("[") - text.count("]"))
    return text if text else None


def parse_model_output(raw: str) -> tuple[dict[str, Any] | None, str]:
    """Parse model raw_text to answer JSON.

    Returns (parsed_dict_or_None, parse_status).
    """
    if not raw or not raw.strip():
        return None, "failed"

    cleaned = _strip_fences(raw)
    try:
        data = json.loads(cleaned)
        if isinstance(data, dict):
            return data, "ok"
        return None, "failed"
    except json.JSONDecodeError:
        repaired = _repair(cleaned)
        if repaired is None:
            return None, "failed"
        try:
            data = json.loads(repaired)
            if isinstance(data, dict):
                return data, "repaired"
        except json.JSONDecodeError:
            pass
        return None, "failed"
