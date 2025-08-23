from fastapi import APIRouter, HTTPException, Header

from src.repositories.conversations import create_conversation, add_message, get_conversation
from src.schemas.conversation import ConversationCreate, ConversationRead
from src.schemas.message import MessageCreate, MessageRead
from src.schemas.summary import SummaryRead
from src.services.llm_service import LLMService
from src.services.summary_service import SummaryService

router = APIRouter()
llm_service = LLMService()
summary_service = SummaryService(llm=llm_service)


@router.post("/conversations", response_model=ConversationRead, status_code=201)
async def create(conv: ConversationCreate) -> ConversationRead:
    c = await create_conversation(conv.title)
    return ConversationRead(id=c.id, title=c.title)


@router.post("/conversations/{conversation_id}/messages", response_model=MessageRead, status_code=201)
async def add(
    conversation_id: int,
    msg: MessageCreate,
) -> MessageRead:
    conv = await get_conversation(conversation_id)
    if not conv:
        raise HTTPException(status_code=404, detail="Conversation not found")
    created = await add_message(conversation_id, msg.role, msg.content, moderated=False)
    is_moderated = await llm_service.moderate(msg.content)
    created.moderated = is_moderated
    await created.save()
    return MessageRead(id=created.id, role=created.role, content=created.content, moderated=created.moderated)


@router.get("/conversations/{conversation_id}/summary", response_model=SummaryRead)
async def summary(conversation_id: int) -> SummaryRead:
    c = await get_conversation(conversation_id)
    if not c:
        raise HTTPException(status_code=404, detail="Conversation not found")
    s = await summary_service.get_or_build_summary(conversation_id)
    return SummaryRead(conversation_id=conversation_id, text=s.text)
