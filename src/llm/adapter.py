from typing import Any, Protocol
from fastapi import HTTPException


class LLMAdapter(Protocol):
    def summarize(self, messages: list[dict[str, Any]]) -> str:
        pass

    def moderate(self, text: str) -> bool:
        pass


class FakeDeterministicLLM:
    BANNED = ("spam", "scam")

    def summarize(self, messages: list[dict[str, Any]]) -> str:
        if not messages:
            raise HTTPException(status_code=404, detail="Conversation doesn't have messages yet")
        flat = " ".join(m["content"].strip() for m in messages if m.get("moderated", True))
        return flat

    def moderate(self, text: str) -> bool:
        lower = text.lower()
        for b in self.BANNED:
            if b in lower:
                return False
        return True
