"""Optimizer mode API routes."""

from uuid import UUID

from fastapi import APIRouter, HTTPException
from sqlalchemy import select

from app.api.deps import DbSession
from app.models import Conversation, Message, TaskRoutingLog
from app.schemas import (
    OptimizerRequest,
    OptimizerResponse,
    RoutingPlanSchema,
    SubtaskResultSchema,
    SubtaskSchema,
    SynthesizedResultSchema,
    TaskRoutingResponse,
    VerificationSchema,
)
from app.services.optimizer import Optimizer, OptimizerConfig

router = APIRouter()


@router.post("/execute", response_model=OptimizerResponse)
async def execute_optimizer(
    request: OptimizerRequest,
    db: DbSession,
    conversation_id: UUID | None = None,
) -> dict:
    """Execute optimizer mode task routing."""
    # Create or get conversation
    if conversation_id:
        result = await db.execute(
            select(Conversation).where(Conversation.id == conversation_id)
        )
        conversation = result.scalar_one_or_none()
        if not conversation:
            raise HTTPException(status_code=404, detail="Conversation not found")
        if conversation.mode != "optimizer":
            raise HTTPException(status_code=400, detail="Conversation is not in optimizer mode")
    else:
        conversation = Conversation(
            mode="optimizer",
            title=request.task[:50] + "..." if len(request.task) > 50 else request.task,
        )
        db.add(conversation)
        await db.flush()

    # Save user message
    user_message = Message(
        conversation_id=conversation.id,
        role="user",
        content=request.task,
    )
    db.add(user_message)
    await db.flush()

    # Configure and run optimizer
    config = OptimizerConfig(
        enable_verification=request.enable_verification,
    )
    optimizer = Optimizer(config)

    try:
        result = await optimizer.execute(request.task)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Optimizer execution failed: {str(e)}")

    # Save assistant message
    assistant_message = Message(
        conversation_id=conversation.id,
        role="assistant",
        content=result.final_result.final_output,
        metadata_={
            "mode": "optimizer",
            "models_used": result.final_result.models_used,
            "quality_score": result.final_result.quality_score,
            "total_cost": result.total_cost,
            "total_time_ms": result.total_time_ms,
        },
    )
    db.add(assistant_message)
    await db.flush()

    # Save task routing log
    task_routing = TaskRoutingLog(
        message_id=assistant_message.id,
        task_type=result.routing_plan.subtasks[0].task_type if result.routing_plan.subtasks else None,
        assigned_model=result.routing_plan.subtasks[0].assigned_model if result.routing_plan.subtasks else None,
        reasoning=result.final_result.summary,
        subtasks={
            st.id: {
                "description": st.description,
                "task_type": st.task_type,
                "assigned_model": st.assigned_model,
                "dependencies": st.dependencies,
            }
            for st in result.routing_plan.subtasks
        },
        verifications={
            v_id: {
                "passed": v.passed,
                "score": v.score,
                "issues": v.issues,
            }
            for v_id, v in result.verifications.items()
        },
        cost_estimate=result.total_cost,
        execution_time_ms=result.total_time_ms,
    )
    db.add(task_routing)
    await db.commit()

    # Build response
    return {
        "original_task": result.original_task,
        "routing_plan": RoutingPlanSchema(
            original_task=result.routing_plan.original_task,
            subtasks=[
                SubtaskSchema(
                    id=s.id,
                    description=s.description,
                    task_type=s.task_type,
                    assigned_model=s.assigned_model,
                    reasoning=s.reasoning,
                    dependencies=s.dependencies,
                )
                for s in result.routing_plan.subtasks
            ],
            estimated_cost=result.routing_plan.estimated_cost,
            estimated_time_ms=result.routing_plan.estimated_time_ms,
        ),
        "subtask_results": [
            SubtaskResultSchema(
                subtask=SubtaskSchema(
                    id=sr.subtask.id,
                    description=sr.subtask.description,
                    task_type=sr.subtask.task_type,
                    assigned_model=sr.subtask.assigned_model,
                    reasoning=sr.subtask.reasoning,
                    dependencies=sr.subtask.dependencies,
                ),
                output=sr.output,
                verification=VerificationSchema(
                    subtask_id=sr.verification.subtask_id,
                    passed=sr.verification.passed,
                    score=sr.verification.score,
                    issues=sr.verification.issues,
                    suggestions=sr.verification.suggestions,
                ),
                token_count=sr.token_count,
                response_time_ms=sr.response_time_ms,
            )
            for sr in result.subtask_results
        ],
        "final_result": SynthesizedResultSchema(
            final_output=result.final_result.final_output,
            summary=result.final_result.summary,
            quality_score=result.final_result.quality_score,
            models_used=result.final_result.models_used,
        ),
        "total_cost": result.total_cost,
        "total_time_ms": result.total_time_ms,
    }


@router.get("/routing/{routing_id}", response_model=TaskRoutingResponse)
async def get_task_routing(
    routing_id: UUID,
    db: DbSession,
) -> dict:
    """Get a specific task routing log."""
    result = await db.execute(
        select(TaskRoutingLog).where(TaskRoutingLog.id == routing_id)
    )
    routing = result.scalar_one_or_none()
    if not routing:
        raise HTTPException(status_code=404, detail="Task routing not found")

    return {
        "id": routing.id,
        "message_id": routing.message_id,
        "task_type": routing.task_type,
        "assigned_model": routing.assigned_model,
        "reasoning": routing.reasoning,
        "subtasks": routing.subtasks,
        "verifications": routing.verifications,
        "cost_estimate": float(routing.cost_estimate) if routing.cost_estimate else None,
        "execution_time_ms": routing.execution_time_ms,
    }


@router.get("/analytics")
async def get_optimizer_analytics(
    db: DbSession,
) -> dict:
    """Get optimizer analytics and statistics."""
    result = await db.execute(select(TaskRoutingLog))
    routings = result.scalars().all()

    if not routings:
        return {
            "total_tasks": 0,
            "total_cost": 0.0,
            "avg_execution_time_ms": 0,
            "models_usage": {},
        }

    total_cost = sum(float(r.cost_estimate) if r.cost_estimate else 0 for r in routings)
    total_time = sum(r.execution_time_ms or 0 for r in routings)

    # Count model usage
    models_usage: dict[str, int] = {}
    for routing in routings:
        if routing.assigned_model:
            models_usage[routing.assigned_model] = models_usage.get(routing.assigned_model, 0) + 1
        if routing.subtasks:
            for subtask in routing.subtasks.values():
                if isinstance(subtask, dict) and "assigned_model" in subtask:
                    model = subtask["assigned_model"]
                    models_usage[model] = models_usage.get(model, 0) + 1

    return {
        "total_tasks": len(routings),
        "total_cost": total_cost,
        "avg_execution_time_ms": total_time // len(routings) if routings else 0,
        "models_usage": models_usage,
    }
