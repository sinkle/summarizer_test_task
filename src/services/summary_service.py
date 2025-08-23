from src.repositories.conversations import list_messages, upsert_summary
from src.models import Summary
from src.services.llm_service import LLMService
from src.settings import settings


class SummaryService:
    def __init__(self, llm: LLMService) -> None:
        self.llm = llm

    async def get_or_build_summary(self, conversation_id: int) -> Summary:
        msgs = await list_messages(conversation_id, moderated_only=True)
        messages_payload = [{"role": m.role, "content": m.content, "moderated": m.moderated} for m in msgs]
        text = await self.llm.summarize(messages_payload)
        summary = await upsert_summary(
            conversation_id, text=text[: settings.SUMMARY_MAX_CHARS], messages_count=len(msgs)
        )
        return summary
