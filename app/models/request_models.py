from typing import List, Optional
from pydantic import BaseModel, Field


class ChatMessageRequest(BaseModel):
    conversation_id: str
    message: str = Field(..., min_length=1, max_length=10000)


class UploadDocumentRequest(BaseModel):
    conversation_id: str
    document_name: Optional[str] = None


class ChatHistoryQuery(BaseModel):
    conversation_id: str
    limit: int = 50
