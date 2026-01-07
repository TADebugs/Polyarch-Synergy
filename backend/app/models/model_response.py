"""Model Response model."""

import uuid
from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import Boolean, DateTime, ForeignKey, Integer, Numeric, String, Text, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base

if TYPE_CHECKING:
    from app.models.council_decision import CouncilDecision


class ModelResponse(Base):
    """Model Response representing an individual AI model's response in a council round."""

    __tablename__ = "model_responses"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )
    council_decision_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("council_decisions.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    model_name: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
    )
    round_number: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )
    is_leader: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=False,
    )
    original_response: Mapped[str] = mapped_column(
        Text,
        nullable=False,
    )
    anonymized_response: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )
    evaluation_score: Mapped[float | None] = mapped_column(
        Numeric(3, 2),
        nullable=True,
    )
    token_count: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True,
    )
    response_time_ms: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True,
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    # Relationships
    council_decision: Mapped["CouncilDecision"] = relationship(
        "CouncilDecision",
        back_populates="model_responses",
    )

    def __repr__(self) -> str:
        return f"<ModelResponse(id={self.id}, model={self.model_name}, round={self.round_number})>"
