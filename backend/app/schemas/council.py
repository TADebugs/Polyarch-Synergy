"""Pydantic schemas for council mode."""

from typing import Any
from uuid import UUID

from pydantic import BaseModel


class CouncilRequest(BaseModel):
    """Request to run council deliberation."""

    question: str
    max_rounds: int = 3
    convergence_threshold: float = 0.8


class AgentResponseSchema(BaseModel):
    """Schema for an agent's response."""

    agent_id: str
    role: str
    content: str
    anonymized_content: str
    token_count: int | None
    response_time_ms: int | None


class RoundEvaluationSchema(BaseModel):
    """Schema for round evaluation."""

    summary: str
    agent_scores: dict[str, float]
    areas_of_agreement: list[str]
    areas_of_disagreement: list[str]
    convergence_level: float
    feedback_for_next_round: str | None


class RoundResultSchema(BaseModel):
    """Schema for a round result."""

    round_number: int
    responses: list[AgentResponseSchema]
    evaluation: RoundEvaluationSchema


class FinalDecisionSchema(BaseModel):
    """Schema for final decision."""

    decision: str
    confidence: float
    reasoning: str
    dissenting_views: list[str]
    key_insights: list[str]


class CouncilResponse(BaseModel):
    """Response from council deliberation."""

    question: str
    decision: FinalDecisionSchema
    rounds: list[RoundResultSchema]
    total_rounds: int
    convergence_achieved: bool
    model_mapping: dict[str, str]


class CouncilDecisionResponse(BaseModel):
    """Stored council decision response."""

    id: UUID
    message_id: UUID
    leader_model: str | None
    total_rounds: int
    final_confidence: float | None
    convergence_achieved: bool
    responses: list[dict[str, Any]]
