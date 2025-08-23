from typing import cast
from src.models import Conversation, Message, Summary


async def create_conversation(title: str) -> Conversation:
    return cast(Conversation, await Conversation.create(title=title))


async def add_message(conversation_id: int, role: str, content: str, moderated: bool) -> Message:
    message = await Message.create(conversation_id=conversation_id, role=role, content=content, moderated=moderated)
    return cast(Message, message)


async def get_conversation(conversation_id: int) -> Conversation | None:
    return cast(Conversation, await Conversation.filter(id=conversation_id).first())


async def list_messages(conversation_id: int, moderated_only: bool = True) -> list[Message]:
    qs = Message.filter(conversation_id=conversation_id).order_by("created_at")
    if moderated_only:
        qs = qs.filter(moderated=True)
    return cast(list[Message], await qs.all())


async def upsert_summary(conversation_id: int, text: str, messages_count: int) -> Summary:
    summary = await Summary.filter(conversation_id=conversation_id).first()
    if summary:
        summary.text = text
        summary.messages_count = messages_count
        await summary.save()
    else:
        summary = await Summary.create(conversation_id=conversation_id, text=text, messages_count=messages_count)
    return cast(Summary, summary)
