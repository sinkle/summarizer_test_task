from pydantic import BaseModel, Field
from typing import Literal


class MessageCreate(BaseModel):
    role: Literal["user", "assistant"]
    content: str = Field(min_length=1)


class MessageRead(BaseModel):
    id: int
    role: Literal["user", "assistant"]
    content: str
    moderated: bool
