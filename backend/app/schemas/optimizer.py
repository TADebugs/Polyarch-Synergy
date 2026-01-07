"""Pydantic schemas for optimizer mode."""

from typing import Any
from uuid import UUID

from pydantic import BaseModel


class OptimizerRequest(BaseModel):
    """Request to run optimizer."""

    task: str
    enable_verification: bool = True


class SubtaskSchema(BaseModel):
    """Schema for a subtask."""

    id: str
    description: str
    task_type: str
    assigned_model: str
    reasoning: str
    dependencies: list[str]


class RoutingPlanSchema(BaseModel):
    """Schema for routing plan."""

    original_task: str
    subtasks: list[SubtaskSchema]
    estimated_cost: float
    estimated_time_ms: int


class VerificationSchema(BaseModel):
    """Schema for verification result."""

    subtask_id: str
    passed: bool
    score: float
    issues: list[str]
    suggestions: list[str]


class SubtaskResultSchema(BaseModel):
    """Schema for subtask result."""

    subtask: SubtaskSchema
    output: str
    verification: VerificationSchema
    token_count: int | None
    response_time_ms: int


class SynthesizedResultSchema(BaseModel):
    """Schema for synthesized result."""

    final_output: str
    summary: str
    quality_score: float
    models_used: list[str]


class OptimizerResponse(BaseModel):
    """Response from optimizer execution."""

    original_task: str
    routing_plan: RoutingPlanSchema
    subtask_results: list[SubtaskResultSchema]
    final_result: SynthesizedResultSchema
    total_cost: float
    total_time_ms: int


class TaskRoutingResponse(BaseModel):
    """Stored task routing response."""

    id: UUID
    message_id: UUID
    task_type: str | None
    assigned_model: str | None
    reasoning: str | None
    subtasks: dict[str, Any] | None
    verifications: dict[str, Any] | None
    cost_estimate: float | None
    execution_time_ms: int | None
