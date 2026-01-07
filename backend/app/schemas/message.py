"""Pydantic schemas for messages."""

from datetime import datetime
from typing import Any, Literal
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class MessageCreate(BaseModel):
    """Schema for creating a message."""

    content: str


class MessageResponse(BaseModel):
    """Schema for message response."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    conversation_id: UUID
    role: Literal["user", "assistant"]
    content: str
    metadata_: dict[str, Any] | None = None
    created_at: datetime


class MessageListResponse(BaseModel):
    """Schema for listing messages."""

    messages: list[MessageResponse]
    total: int
