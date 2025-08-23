from pydantic import BaseModel


class SummaryRead(BaseModel):
    conversation_id: int
    text: str
