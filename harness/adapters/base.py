"""ModelAdapter interface — Week 1."""
from typing import Protocol, Any
from pydantic import BaseModel

class ModelResponse(BaseModel):
    text: str
    raw: Any = None
    parse_status: str = "ok"

class ModelAdapter(Protocol):
    def generate(self, question: str, passages: list[str]) -> ModelResponse:
        ...
