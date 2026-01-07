"""Pydantic schemas for conversations."""

from datetime import datetime
from typing import Literal
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class ConversationCreate(BaseModel):
    """Schema for creating a conversation."""

    mode: Literal["council", "optimizer"]
    title: str | None = None


class ConversationUpdate(BaseModel):
    """Schema for updating a conversation."""

    title: str | None = None


class ConversationResponse(BaseModel):
    """Schema for conversation response."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    mode: str
    title: str | None
    created_at: datetime
    updated_at: datetime


class ConversationListResponse(BaseModel):
    """Schema for listing conversations."""

    conversations: list[ConversationResponse]
    total: int
