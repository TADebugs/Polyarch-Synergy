"""Council mode API routes."""

from uuid import UUID

from fastapi import APIRouter, HTTPException
from sqlalchemy import select

from app.api.deps import DbSession
from app.models import Conversation, CouncilDecision, Message, ModelResponse
from app.schemas import (
    AgentResponseSchema,
    CouncilDecisionResponse,
    CouncilRequest,
    CouncilResponse,
    FinalDecisionSchema,
    MessageCreate,
    MessageResponse,
    RoundEvaluationSchema,
    RoundResultSchema,
)
from app.services.council import AgentConfig, Council, CouncilConfig

router = APIRouter()


@router.post("/execute", response_model=CouncilResponse)
async def execute_council(
    request: CouncilRequest,
    db: DbSession,
    conversation_id: UUID | None = None,
) -> dict:
    """Execute a council deliberation."""
    # Create or get conversation
    if conversation_id:
        result = await db.execute(
            select(Conversation).where(Conversation.id == conversation_id)
        )
        conversation = result.scalar_one_or_none()
        if not conversation:
            raise HTTPException(status_code=404, detail="Conversation not found")
        if conversation.mode != "council":
            raise HTTPException(status_code=400, detail="Conversation is not in council mode")
    else:
        conversation = Conversation(
            mode="council",
            title=request.question[:50] + "..." if len(request.question) > 50 else request.question,
        )
        db.add(conversation)
        await db.flush()

    # Save user message
    user_message = Message(
        conversation_id=conversation.id,
        role="user",
        content=request.question,
    )
    db.add(user_message)
    await db.flush()

    # Configure and run council
    config = CouncilConfig(
        max_rounds=request.max_rounds,
        convergence_threshold=request.convergence_threshold,
    )
    council = Council(config)

    try:
        result = await council.deliberate(request.question)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Council execution failed: {str(e)}")

    # Save assistant message
    assistant_message = Message(
        conversation_id=conversation.id,
        role="assistant",
        content=result.decision.decision,
        metadata_={
            "mode": "council",
            "total_rounds": result.total_rounds,
            "confidence": result.decision.confidence,
            "convergence_achieved": result.convergence_achieved,
        },
    )
    db.add(assistant_message)
    await db.flush()

    # Save council decision
    council_decision = CouncilDecision(
        message_id=assistant_message.id,
        leader_model=config.leader_model,
        total_rounds=result.total_rounds,
        final_confidence=result.decision.confidence,
        convergence_achieved=result.convergence_achieved,
    )
    db.add(council_decision)
    await db.flush()

    # Save model responses
    for round_result in result.rounds:
        for agent_response in round_result.responses:
            model_response = ModelResponse(
                council_decision_id=council_decision.id,
                model_name=agent_response.model,
                round_number=round_result.round_number,
                is_leader=False,
                original_response=agent_response.content,
                anonymized_response=agent_response.anonymized_content,
                evaluation_score=round_result.evaluation.agent_scores.get(agent_response.agent_id),
                token_count=agent_response.token_count,
                response_time_ms=agent_response.response_time_ms,
            )
            db.add(model_response)

    await db.commit()

    # Build response
    return {
        "question": result.question,
        "decision": FinalDecisionSchema(
            decision=result.decision.decision,
            confidence=result.decision.confidence,
            reasoning=result.decision.reasoning,
            dissenting_views=result.decision.dissenting_views,
            key_insights=result.decision.key_insights,
        ),
        "rounds": [
            RoundResultSchema(
                round_number=r.round_number,
                responses=[
                    AgentResponseSchema(
                        agent_id=resp.agent_id,
                        role=resp.role,
                        content=resp.content,
                        anonymized_content=resp.anonymized_content,
                        token_count=resp.token_count,
                        response_time_ms=resp.response_time_ms,
                    )
                    for resp in r.responses
                ],
                evaluation=RoundEvaluationSchema(
                    summary=r.evaluation.summary,
                    agent_scores=r.evaluation.agent_scores,
                    areas_of_agreement=r.evaluation.areas_of_agreement,
                    areas_of_disagreement=r.evaluation.areas_of_disagreement,
                    convergence_level=r.evaluation.convergence_level,
                    feedback_for_next_round=r.evaluation.feedback_for_next_round,
                ),
            )
            for r in result.rounds
        ],
        "total_rounds": result.total_rounds,
        "convergence_achieved": result.convergence_achieved,
        "model_mapping": result.model_mapping,
    }


@router.get("/decision/{decision_id}", response_model=CouncilDecisionResponse)
async def get_council_decision(
    decision_id: UUID,
    db: DbSession,
) -> dict:
    """Get a specific council decision with all responses."""
    result = await db.execute(
        select(CouncilDecision).where(CouncilDecision.id == decision_id)
    )
    decision = result.scalar_one_or_none()
    if not decision:
        raise HTTPException(status_code=404, detail="Council decision not found")

    # Get associated responses
    responses_result = await db.execute(
        select(ModelResponse)
        .where(ModelResponse.council_decision_id == decision_id)
        .order_by(ModelResponse.round_number, ModelResponse.created_at)
    )
    responses = responses_result.scalars().all()

    return {
        "id": decision.id,
        "message_id": decision.message_id,
        "leader_model": decision.leader_model,
        "total_rounds": decision.total_rounds,
        "final_confidence": float(decision.final_confidence) if decision.final_confidence else None,
        "convergence_achieved": decision.convergence_achieved,
        "responses": [
            {
                "model_name": r.model_name,
                "round_number": r.round_number,
                "is_leader": r.is_leader,
                "anonymized_response": r.anonymized_response,
                "evaluation_score": float(r.evaluation_score) if r.evaluation_score else None,
            }
            for r in responses
        ],
    }


@router.get("/history/{conversation_id}")
async def get_council_history(
    conversation_id: UUID,
    db: DbSession,
) -> dict:
    """Get council decision history for a conversation."""
    # Verify conversation exists
    conv_result = await db.execute(
        select(Conversation).where(Conversation.id == conversation_id)
    )
    conversation = conv_result.scalar_one_or_none()
    if not conversation:
        raise HTTPException(status_code=404, detail="Conversation not found")

    # Get all messages with council decisions
    messages_result = await db.execute(
        select(Message)
        .where(Message.conversation_id == conversation_id)
        .where(Message.role == "assistant")
        .order_by(Message.created_at.asc())
    )
    messages = messages_result.scalars().all()

    decisions = []
    for message in messages:
        decision_result = await db.execute(
            select(CouncilDecision).where(CouncilDecision.message_id == message.id)
        )
        decision = decision_result.scalar_one_or_none()
        if decision:
            decisions.append({
                "message_id": message.id,
                "decision_id": decision.id,
                "content": message.content,
                "total_rounds": decision.total_rounds,
                "confidence": float(decision.final_confidence) if decision.final_confidence else None,
                "convergence_achieved": decision.convergence_achieved,
                "created_at": message.created_at,
            })

    return {
        "conversation_id": conversation_id,
        "decisions": decisions,
    }
