"""WebSocket API for streaming responses."""

import json
from typing import Any
from uuid import UUID

from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import AsyncSessionLocal
from app.models import Conversation, Message
from app.services.ai_clients import AIClientFactory
from app.services.council import Council, CouncilConfig
from app.services.optimizer import Optimizer, OptimizerConfig

router = APIRouter()


class ConnectionManager:
    """Manages WebSocket connections."""

    def __init__(self):
        self.active_connections: dict[str, WebSocket] = {}

    async def connect(self, websocket: WebSocket, client_id: str):
        await websocket.accept()
        self.active_connections[client_id] = websocket

    def disconnect(self, client_id: str):
        if client_id in self.active_connections:
            del self.active_connections[client_id]

    async def send_json(self, client_id: str, data: dict[str, Any]):
        if client_id in self.active_connections:
            await self.active_connections[client_id].send_json(data)


manager = ConnectionManager()


@router.websocket("/stream/{client_id}")
async def websocket_stream(websocket: WebSocket, client_id: str):
    """WebSocket endpoint for streaming AI responses."""
    await manager.connect(websocket, client_id)

    try:
        while True:
            # Receive message from client
            data = await websocket.receive_json()

            mode = data.get("mode", "council")
            content = data.get("content", "")
            conversation_id = data.get("conversation_id")

            if not content:
                await manager.send_json(client_id, {
                    "type": "error",
                    "error": "No content provided",
                })
                continue

            async with AsyncSessionLocal() as db:
                try:
                    if mode == "council":
                        await handle_council_stream(
                            db, manager, client_id, content, conversation_id
                        )
                    elif mode == "optimizer":
                        await handle_optimizer_stream(
                            db, manager, client_id, content, conversation_id
                        )
                    else:
                        await manager.send_json(client_id, {
                            "type": "error",
                            "error": f"Unknown mode: {mode}",
                        })
                except Exception as e:
                    await manager.send_json(client_id, {
                        "type": "error",
                        "error": str(e),
                    })

    except WebSocketDisconnect:
        manager.disconnect(client_id)


async def handle_council_stream(
    db: AsyncSession,
    manager: ConnectionManager,
    client_id: str,
    question: str,
    conversation_id: str | None,
):
    """Handle streaming council deliberation."""
    # Create or get conversation
    if conversation_id:
        result = await db.execute(
            select(Conversation).where(Conversation.id == UUID(conversation_id))
        )
        conversation = result.scalar_one_or_none()
        if not conversation:
            await manager.send_json(client_id, {
                "type": "error",
                "error": "Conversation not found",
            })
            return
    else:
        conversation = Conversation(
            mode="council",
            title=question[:50] + "..." if len(question) > 50 else question,
        )
        db.add(conversation)
        await db.flush()

    # Save user message
    user_message = Message(
        conversation_id=conversation.id,
        role="user",
        content=question,
    )
    db.add(user_message)
    await db.flush()

    # Notify client of start
    await manager.send_json(client_id, {
        "type": "start",
        "mode": "council",
        "conversation_id": str(conversation.id),
    })

    # Run council with progress updates
    config = CouncilConfig(max_rounds=3)
    council = Council(config)

    async def on_round_complete(round_result):
        await manager.send_json(client_id, {
            "type": "round_complete",
            "round_number": round_result.round_number,
            "convergence": round_result.evaluation.convergence_level,
            "agent_count": len(round_result.responses),
        })

    result = await council.deliberate(question)

    # Send round updates
    for round_result in result.rounds:
        await manager.send_json(client_id, {
            "type": "round",
            "round_number": round_result.round_number,
            "responses": [
                {
                    "agent_id": r.agent_id,
                    "content": r.anonymized_content[:200] + "..." if len(r.anonymized_content) > 200 else r.anonymized_content,
                }
                for r in round_result.responses
            ],
            "convergence": round_result.evaluation.convergence_level,
        })

    # Save assistant message
    assistant_message = Message(
        conversation_id=conversation.id,
        role="assistant",
        content=result.decision.decision,
        metadata_={
            "mode": "council",
            "total_rounds": result.total_rounds,
            "confidence": result.decision.confidence,
        },
    )
    db.add(assistant_message)
    await db.commit()

    # Send final result
    await manager.send_json(client_id, {
        "type": "complete",
        "decision": result.decision.decision,
        "confidence": result.decision.confidence,
        "total_rounds": result.total_rounds,
        "convergence_achieved": result.convergence_achieved,
        "model_mapping": result.model_mapping,
    })


async def handle_optimizer_stream(
    db: AsyncSession,
    manager: ConnectionManager,
    client_id: str,
    task: str,
    conversation_id: str | None,
):
    """Handle streaming optimizer execution."""
    # Create or get conversation
    if conversation_id:
        result = await db.execute(
            select(Conversation).where(Conversation.id == UUID(conversation_id))
        )
        conversation = result.scalar_one_or_none()
        if not conversation:
            await manager.send_json(client_id, {
                "type": "error",
                "error": "Conversation not found",
            })
            return
    else:
        conversation = Conversation(
            mode="optimizer",
            title=task[:50] + "..." if len(task) > 50 else task,
        )
        db.add(conversation)
        await db.flush()

    # Save user message
    user_message = Message(
        conversation_id=conversation.id,
        role="user",
        content=task,
    )
    db.add(user_message)
    await db.flush()

    # Notify client of start
    await manager.send_json(client_id, {
        "type": "start",
        "mode": "optimizer",
        "conversation_id": str(conversation.id),
    })

    # Run optimizer with progress updates
    config = OptimizerConfig()
    optimizer = Optimizer(config)

    async def on_subtask_complete(subtask_result):
        await manager.send_json(client_id, {
            "type": "subtask_complete",
            "subtask_id": subtask_result.subtask.id,
            "model": subtask_result.subtask.assigned_model,
            "passed": subtask_result.verification.passed,
        })

    result = await optimizer.execute(task)

    # Send routing plan
    await manager.send_json(client_id, {
        "type": "routing_plan",
        "subtasks": [
            {
                "id": s.id,
                "description": s.description,
                "model": s.assigned_model,
                "task_type": s.task_type,
            }
            for s in result.routing_plan.subtasks
        ],
    })

    # Send subtask results
    for sr in result.subtask_results:
        await manager.send_json(client_id, {
            "type": "subtask_result",
            "subtask_id": sr.subtask.id,
            "output_preview": sr.output[:300] + "..." if len(sr.output) > 300 else sr.output,
            "verification_score": sr.verification.score,
        })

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
        },
    )
    db.add(assistant_message)
    await db.commit()

    # Send final result
    await manager.send_json(client_id, {
        "type": "complete",
        "final_output": result.final_result.final_output,
        "quality_score": result.final_result.quality_score,
        "models_used": result.final_result.models_used,
        "total_cost": result.total_cost,
        "total_time_ms": result.total_time_ms,
    })
