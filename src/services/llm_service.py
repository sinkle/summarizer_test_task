import asyncio
from typing import Any
from src.llm.adapter import LLMAdapter, FakeDeterministicLLM
from src.settings import settings


class LLMService:
    def __init__(self, adapter: LLMAdapter | None = None) -> None:
        self.adapter: LLMAdapter = adapter or FakeDeterministicLLM()
        self.timeout = settings.LLM_TIMEOUT_SECONDS

    async def moderate(self, text: str) -> bool:
        loop = asyncio.get_event_loop()
        try:
            return await asyncio.wait_for(loop.run_in_executor(None, self.adapter.moderate, text), timeout=self.timeout)
        except asyncio.TimeoutError:
            return False
        except Exception:
            return False

    async def summarize(self, messages: list[dict[str, Any]]) -> str:
        loop = asyncio.get_event_loop()
        try:
            return await asyncio.wait_for(
                loop.run_in_executor(None, self.adapter.summarize, messages), timeout=self.timeout
            )
        except asyncio.TimeoutError:
            return "No content yet."
        except Exception:
            return "No content yet."
