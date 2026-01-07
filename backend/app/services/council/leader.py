"""Council leader that evaluates responses and synthesizes decisions."""

from dataclasses import dataclass

from app.services.ai_clients import AIClientFactory, ModelType
from app.services.council.anonymizer import AnonymizedResponse


@dataclass
class RoundEvaluation:
    """Evaluation of a council round."""

    summary: str
    agent_scores: dict[str, float]  # agent_id -> score (0-1)
    areas_of_agreement: list[str]
    areas_of_disagreement: list[str]
    convergence_level: float  # 0-1, how close to consensus
    feedback_for_next_round: str | None
    should_continue: bool


@dataclass
class FinalDecision:
    """Final synthesized decision from the council."""

    decision: str
    confidence: float  # 0-1
    reasoning: str
    dissenting_views: list[str]
    key_insights: list[str]


LEADER_SYSTEM_PROMPT = """You are the Council Leader, responsible for evaluating anonymous agent responses and synthesizing final decisions.

Your responsibilities:
1. Evaluate each agent's argument on its merits (logic, evidence, reasoning)
2. Weight arguments by quality, not by frequency of agreement
3. Identify areas of consensus and disagreement
4. Provide constructive feedback to guide further discussion
5. Synthesize a final decision when appropriate convergence is reached

Important:
- Remain neutral and objective
- Judge arguments anonymously - you don't know which AI model made each response
- Focus on the strength of reasoning, not persuasive language
- Acknowledge valid points even from minority positions
- Be decisive when sufficient deliberation has occurred

Output your evaluations in a structured format."""


class CouncilLeader:
    """The leader who evaluates and synthesizes council deliberations."""

    def __init__(self, model: ModelType = "claude-sonnet-4-20250514"):
        self.model = model
        self.client = AIClientFactory.get_client(model)

    async def evaluate_round(
        self,
        question: str,
        responses: list[AnonymizedResponse],
        round_number: int,
        max_rounds: int,
    ) -> RoundEvaluation:
        """Evaluate a round of council responses."""
        responses_text = "\n\n".join(
            f"[{resp.agent_id}]:\n{resp.content}" for resp in responses
        )

        prompt = f"""Evaluate this round of council deliberation.

Original Question:
{question}

Round {round_number} of {max_rounds}

Agent Responses:
{responses_text}

Please provide:
1. A brief summary of the key points raised
2. Score each agent's contribution (0-1 scale based on reasoning quality)
3. List areas where agents agree
4. List areas where agents disagree
5. Rate the overall convergence toward consensus (0-1)
6. If more rounds are needed, provide specific feedback for agents
7. Should deliberation continue? (Consider if round {round_number} of {max_rounds})

Format your response as:
SUMMARY: [Your summary]
SCORES: [Agent A: X.X, Agent B: X.X, ...]
AGREEMENT: [Bullet points]
DISAGREEMENT: [Bullet points]
CONVERGENCE: [0.0-1.0]
FEEDBACK: [Guidance for next round, or "None needed"]
CONTINUE: [Yes/No]"""

        response = await self.client.generate(
            prompt=prompt,
            system_prompt=LEADER_SYSTEM_PROMPT,
            temperature=0.3,  # Lower temperature for consistent evaluation
        )

        # Parse the response (simplified parsing)
        return self._parse_evaluation(response.content, responses)

    async def synthesize_decision(
        self,
        question: str,
        all_responses: list[list[AnonymizedResponse]],
        evaluations: list[RoundEvaluation],
    ) -> FinalDecision:
        """Synthesize a final decision from all deliberation rounds."""
        # Compile all rounds
        rounds_text = ""
        for i, (responses, evaluation) in enumerate(zip(all_responses, evaluations), 1):
            responses_text = "\n".join(
                f"  [{resp.agent_id}]: {resp.content[:200]}..."
                if len(resp.content) > 200 else f"  [{resp.agent_id}]: {resp.content}"
                for resp in responses
            )
            rounds_text += f"\n--- Round {i} ---\n{responses_text}\n"
            rounds_text += f"Convergence: {evaluation.convergence_level:.2f}\n"

        prompt = f"""Synthesize the final council decision.

Original Question:
{question}

Deliberation Summary:
{rounds_text}

Based on all rounds of deliberation, provide:
1. The final decision/answer (comprehensive but concise)
2. Your confidence level (0-1)
3. The key reasoning that led to this decision
4. Any significant dissenting views that should be noted
5. The most valuable insights from the deliberation

Format your response as:
DECISION: [Your synthesized decision]
CONFIDENCE: [0.0-1.0]
REASONING: [Key reasoning]
DISSENT: [Dissenting views, or "None"]
INSIGHTS: [Key insights as bullet points]"""

        response = await self.client.generate(
            prompt=prompt,
            system_prompt=LEADER_SYSTEM_PROMPT,
            temperature=0.4,
        )

        return self._parse_decision(response.content)

    def _parse_evaluation(
        self, content: str, responses: list[AnonymizedResponse]
    ) -> RoundEvaluation:
        """Parse evaluation response into structured format."""
        lines = content.split("\n")

        summary = ""
        scores: dict[str, float] = {}
        agreement: list[str] = []
        disagreement: list[str] = []
        convergence = 0.5
        feedback = None
        should_continue = True

        current_section = None
        for line in lines:
            line = line.strip()
            if line.startswith("SUMMARY:"):
                summary = line.replace("SUMMARY:", "").strip()
                current_section = "summary"
            elif line.startswith("SCORES:"):
                scores_text = line.replace("SCORES:", "").strip()
                # Parse scores like "Agent A: 0.8, Agent B: 0.7"
                for part in scores_text.split(","):
                    if ":" in part:
                        agent, score = part.split(":", 1)
                        try:
                            scores[agent.strip()] = float(score.strip())
                        except ValueError:
                            pass
                current_section = "scores"
            elif line.startswith("AGREEMENT:"):
                current_section = "agreement"
            elif line.startswith("DISAGREEMENT:"):
                current_section = "disagreement"
            elif line.startswith("CONVERGENCE:"):
                try:
                    convergence = float(line.replace("CONVERGENCE:", "").strip())
                except ValueError:
                    convergence = 0.5
                current_section = "convergence"
            elif line.startswith("FEEDBACK:"):
                feedback_text = line.replace("FEEDBACK:", "").strip()
                feedback = None if feedback_text.lower() == "none needed" else feedback_text
                current_section = "feedback"
            elif line.startswith("CONTINUE:"):
                continue_text = line.replace("CONTINUE:", "").strip().lower()
                should_continue = continue_text in ("yes", "true", "1")
                current_section = "continue"
            elif line.startswith("-") or line.startswith("•"):
                if current_section == "agreement":
                    agreement.append(line.lstrip("-•").strip())
                elif current_section == "disagreement":
                    disagreement.append(line.lstrip("-•").strip())

        # Fill in missing scores with default
        for resp in responses:
            if resp.agent_id not in scores:
                scores[resp.agent_id] = 0.5

        return RoundEvaluation(
            summary=summary or "Evaluation completed",
            agent_scores=scores,
            areas_of_agreement=agreement,
            areas_of_disagreement=disagreement,
            convergence_level=max(0.0, min(1.0, convergence)),
            feedback_for_next_round=feedback,
            should_continue=should_continue,
        )

    def _parse_decision(self, content: str) -> FinalDecision:
        """Parse final decision response into structured format."""
        lines = content.split("\n")

        decision = ""
        confidence = 0.7
        reasoning = ""
        dissent: list[str] = []
        insights: list[str] = []

        current_section = None
        for line in lines:
            line = line.strip()
            if line.startswith("DECISION:"):
                decision = line.replace("DECISION:", "").strip()
                current_section = "decision"
            elif line.startswith("CONFIDENCE:"):
                try:
                    confidence = float(line.replace("CONFIDENCE:", "").strip())
                except ValueError:
                    confidence = 0.7
                current_section = "confidence"
            elif line.startswith("REASONING:"):
                reasoning = line.replace("REASONING:", "").strip()
                current_section = "reasoning"
            elif line.startswith("DISSENT:"):
                dissent_text = line.replace("DISSENT:", "").strip()
                if dissent_text.lower() != "none":
                    dissent.append(dissent_text)
                current_section = "dissent"
            elif line.startswith("INSIGHTS:"):
                current_section = "insights"
            elif line.startswith("-") or line.startswith("•"):
                item = line.lstrip("-•").strip()
                if current_section == "dissent":
                    dissent.append(item)
                elif current_section == "insights":
                    insights.append(item)
            elif current_section == "decision" and line:
                decision += " " + line
            elif current_section == "reasoning" and line:
                reasoning += " " + line

        return FinalDecision(
            decision=decision or "No clear decision reached",
            confidence=max(0.0, min(1.0, confidence)),
            reasoning=reasoning or "Based on council deliberation",
            dissenting_views=dissent,
            key_insights=insights,
        )
