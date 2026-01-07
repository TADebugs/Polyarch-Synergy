"""Main council orchestrator."""

import asyncio
from dataclasses import dataclass, field
from typing import Callable

from app.services.ai_clients import ModelType
from app.services.council.agent import AgentConfig, AgentRole, CouncilAgent
from app.services.council.anonymizer import AnonymizedResponse, ResponseAnonymizer
from app.services.council.leader import CouncilLeader, FinalDecision, RoundEvaluation


@dataclass
class AgentResponse:
    """Response from an agent with metadata."""

    agent_id: str
    model: str
    role: AgentRole
    content: str
    anonymized_content: str
    token_count: int | None
    response_time_ms: int | None


@dataclass
class RoundResult:
    """Result of a single deliberation round."""

    round_number: int
    responses: list[AgentResponse]
    evaluation: RoundEvaluation


@dataclass
class CouncilConfig:
    """Configuration for a council session."""

    max_rounds: int = 3
    convergence_threshold: float = 0.8
    leader_model: ModelType = "claude-sonnet-4-20250514"
    agents: list[AgentConfig] = field(default_factory=list)

    def __post_init__(self):
        if not self.agents:
            # Default diverse agent configuration
            self.agents = [
                AgentConfig(model="claude-sonnet-4-20250514", role="analytical"),
                AgentConfig(model="gpt-4o", role="creative"),
                AgentConfig(model="gpt-4o-mini", role="skeptical"),
            ]


@dataclass
class CouncilResult:
    """Full result of a council deliberation."""

    question: str
    decision: FinalDecision
    rounds: list[RoundResult]
    total_rounds: int
    convergence_achieved: bool
    model_mapping: dict[str, str]  # agent_id -> model


class Council:
    """Orchestrates multi-agent council deliberations."""

    def __init__(self, config: CouncilConfig | None = None):
        self.config = config or CouncilConfig()
        self.agents = [CouncilAgent(agent_config) for agent_config in self.config.agents]
        self.leader = CouncilLeader(self.config.leader_model)
        self.anonymizer = ResponseAnonymizer()

    async def deliberate(
        self,
        question: str,
        on_round_complete: Callable[[RoundResult], None] | None = None,
    ) -> CouncilResult:
        """Run a full council deliberation on a question."""
        self.anonymizer.reset()
        rounds: list[RoundResult] = []
        all_anonymous_responses: list[list[AnonymizedResponse]] = []
        evaluations: list[RoundEvaluation] = []
        convergence_achieved = False

        for round_num in range(1, self.config.max_rounds + 1):
            # Get previous anonymized responses for context
            previous_contents = None
            if rounds:
                previous_contents = [r.anonymized_content for r in rounds[-1].responses]

            # Execute round
            round_result, anonymous_responses = await self._execute_round(
                question=question,
                round_number=round_num,
                previous_responses=previous_contents,
            )
            rounds.append(round_result)
            all_anonymous_responses.append(anonymous_responses)
            evaluations.append(round_result.evaluation)

            # Notify callback
            if on_round_complete:
                on_round_complete(round_result)

            # Check for convergence or early termination
            if round_result.evaluation.convergence_level >= self.config.convergence_threshold:
                convergence_achieved = True
                break
            if not round_result.evaluation.should_continue:
                break

        # Synthesize final decision
        decision = await self.leader.synthesize_decision(
            question=question,
            all_responses=all_anonymous_responses,
            evaluations=evaluations,
        )

        return CouncilResult(
            question=question,
            decision=decision,
            rounds=rounds,
            total_rounds=len(rounds),
            convergence_achieved=convergence_achieved,
            model_mapping=self.anonymizer.get_model_mapping(),
        )

    async def _execute_round(
        self,
        question: str,
        round_number: int,
        previous_responses: list[str] | None,
    ) -> tuple[RoundResult, list[AnonymizedResponse]]:
        """Execute a single round of deliberation."""
        # Get responses from all agents concurrently
        tasks = [
            agent.respond(
                question=question,
                previous_responses=previous_responses,
                round_number=round_number,
            )
            for agent in self.agents
        ]
        ai_responses = await asyncio.gather(*tasks)

        # Anonymize responses
        agent_responses: list[AgentResponse] = []
        anonymous_responses: list[AnonymizedResponse] = []

        for agent, ai_response in zip(self.agents, ai_responses):
            anonymized = self.anonymizer.anonymize(ai_response.content, agent.model)
            anonymous_responses.append(anonymized)

            agent_responses.append(
                AgentResponse(
                    agent_id=anonymized.agent_id,
                    model=agent.model,
                    role=agent.role,
                    content=ai_response.content,
                    anonymized_content=anonymized.content,
                    token_count=ai_response.token_count,
                    response_time_ms=ai_response.response_time_ms,
                )
            )

        # Leader evaluates the round
        evaluation = await self.leader.evaluate_round(
            question=question,
            responses=anonymous_responses,
            round_number=round_number,
            max_rounds=self.config.max_rounds,
        )

        return (
            RoundResult(
                round_number=round_number,
                responses=agent_responses,
                evaluation=evaluation,
            ),
            anonymous_responses,
        )
