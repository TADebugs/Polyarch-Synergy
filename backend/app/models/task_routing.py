"""Task Routing Log model."""

import uuid
from datetime import datetime
from typing import TYPE_CHECKING, Any

from sqlalchemy import JSON, DateTime, ForeignKey, Integer, Numeric, String, Text, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base

if TYPE_CHECKING:
    from app.models.message import Message


class TaskRoutingLog(Base):
    """Task Routing Log representing optimizer mode task decomposition and routing."""

    __tablename__ = "task_routing_logs"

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
    task_type: Mapped[str | None] = mapped_column(
        String(50),
        nullable=True,
    )
    assigned_model: Mapped[str | None] = mapped_column(
        String(50),
        nullable=True,
    )
    reasoning: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )
    subtasks: Mapped[dict[str, Any] | None] = mapped_column(
        JSON,
        nullable=True,
    )
    verifications: Mapped[dict[str, Any] | None] = mapped_column(
        JSON,
        nullable=True,
    )
    cost_estimate: Mapped[float | None] = mapped_column(
        Numeric(10, 4),
        nullable=True,
    )
    execution_time_ms: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True,
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    # Relationships
    message: Mapped["Message"] = relationship(
        "Message",
        back_populates="task_routing",
    )

    def __repr__(self) -> str:
        return f"<TaskRoutingLog(id={self.id}, type={self.task_type}, model={self.assigned_model})>"
