from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, Field


class Message(BaseModel):
    role: str
    content: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)


class Document(BaseModel):
    document_id: str
    name: str
    size: int
    pages: Optional[int] = None
    content: Optional[str] = None
    embeddings: Optional[List[float]] = None
    uploaded_at: datetime = Field(default_factory=datetime.utcnow)


class Conversation(BaseModel):
    conversation_id: str
    user_id: Optional[str] = None
    title: Optional[str] = None
    messages: List[Message] = Field(default_factory=list)
    documents: List[Document] = Field(default_factory=list)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    metadata: dict = Field(default_factory=dict)

    class Config:
        json_schema_extra = {
            "example": {
                "conversation_id": "conv_123",
                "user_id": "user_456",
                "title": "PDF Analysis",
                "messages": [
                    {"role": "user", "content": "What is in the PDF?"}
                ],
                "documents": [],
                "created_at": "2024-01-01T00:00:00",
                "updated_at": "2024-01-01T00:00:00"
            }
        }
