"""Council Decision model."""

import uuid
from datetime import datetime
from typing import TYPE_CHECKING, List

from sqlalchemy import Boolean, DateTime, ForeignKey, Integer, Numeric, String, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base

if TYPE_CHECKING:
    from app.models.message import Message
    from app.models.model_response import ModelResponse


class CouncilDecision(Base):
    """Council Decision model representing a multi-agent debate result."""

    __tablename__ = "council_decisions"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )
    message_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("messages.id", ondelete="CASCADE"),
        nullable=False,
        unique=True,
        index=True,
    )
    leader_model: Mapped[str | None] = mapped_column(
        String(50),
        nullable=True,
    )
    total_rounds: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=1,
    )
    final_confidence: Mapped[float | None] = mapped_column(
        Numeric(3, 2),
        nullable=True,
    )
    convergence_achieved: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=False,
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    # Relationships
    message: Mapped["Message"] = relationship(
        "Message",
        back_populates="council_decision",
    )
    model_responses: Mapped[List["ModelResponse"]] = relationship(
        "ModelResponse",
        back_populates="council_decision",
        cascade="all, delete-orphan",
        order_by="ModelResponse.round_number, ModelResponse.created_at",
    )

    def __repr__(self) -> str:
        return f"<CouncilDecision(id={self.id}, rounds={self.total_rounds}, confidence={self.final_confidence})>"
