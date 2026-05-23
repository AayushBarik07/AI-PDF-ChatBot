from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel


class HealthCheckResponse(BaseModel):
    status: str
    environment: str
    version: str = "1.0.0"
    timestamp: datetime


class ChatMessage(BaseModel):
    role: str
    content: str
    timestamp: Optional[datetime] = None


class ChatResponse(BaseModel):
    conversation_id: str
    message: str
    sources: Optional[List[dict]] = None
    timestamp: datetime


class DocumentResponse(BaseModel):
    document_id: str
    name: str
    size: int
    pages: Optional[int] = None
    uploaded_at: datetime


class ConversationResponse(BaseModel):
    conversation_id: str
    title: Optional[str] = None
    message_count: int
    document_count: int
    created_at: datetime
    updated_at: datetime


class ChatHistoryResponse(BaseModel):
    conversation_id: str
    messages: List[ChatMessage]
    documents: List[DocumentResponse]
