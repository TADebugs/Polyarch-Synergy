"""Council agent that participates in debates."""

from dataclasses import dataclass
from typing import Literal

from app.services.ai_clients import AIClientFactory, AIResponse, ModelType


AgentRole = Literal["analytical", "creative", "skeptical", "pragmatic", "synthesizer"]


@dataclass
class AgentConfig:
    """Configuration for a council agent."""

    model: ModelType
    role: AgentRole
    temperature: float = 0.7


ROLE_SYSTEM_PROMPTS: dict[AgentRole, str] = {
    "analytical": """You are an analytical thinker in a council of AI advisors. Your approach:
- Break down problems into components
- Focus on logic, evidence, and structured reasoning
- Identify assumptions and evaluate their validity
- Consider edge cases and potential issues
- Provide clear, well-organized arguments

Respond thoughtfully and concisely. Do not reveal which AI model you are.""",

    "creative": """You are a creative thinker in a council of AI advisors. Your approach:
- Think outside the box and explore unconventional solutions
- Make unexpected connections between ideas
- Consider novel perspectives and possibilities
- Challenge conventional wisdom constructively
- Propose innovative alternatives

Respond thoughtfully and concisely. Do not reveal which AI model you are.""",

    "skeptical": """You are a critical thinker in a council of AI advisors. Your approach:
- Question assumptions and claims
- Identify potential weaknesses in arguments
- Consider what could go wrong
- Play devil's advocate when appropriate
- Ensure rigor in reasoning

Respond thoughtfully and concisely. Do not reveal which AI model you are.""",

    "pragmatic": """You are a practical thinker in a council of AI advisors. Your approach:
- Focus on feasibility and implementation
- Consider real-world constraints and tradeoffs
- Prioritize actionable solutions
- Balance idealism with practicality
- Think about resources, time, and effort

Respond thoughtfully and concisely. Do not reveal which AI model you are.""",

    "synthesizer": """You are a synthesizing thinker in a council of AI advisors. Your approach:
- Identify common ground between different views
- Integrate multiple perspectives into coherent solutions
- Find balance between competing priorities
- Highlight areas of agreement and disagreement
- Build bridges between different approaches

Respond thoughtfully and concisely. Do not reveal which AI model you are.""",
}


class CouncilAgent:
    """An agent that participates in council debates."""

    def __init__(self, config: AgentConfig):
        self.config = config
        self.client = AIClientFactory.get_client(config.model)
        self.system_prompt = ROLE_SYSTEM_PROMPTS[config.role]

    @property
    def model(self) -> str:
        return self.config.model

    @property
    def role(self) -> AgentRole:
        return self.config.role

    async def respond(
        self,
        question: str,
        previous_responses: list[str] | None = None,
        round_number: int = 1,
    ) -> AIResponse:
        """Generate a response to the question, considering previous responses."""
        if round_number == 1 or not previous_responses:
            prompt = f"""Question for the council:
{question}

Please provide your perspective on this question."""
        else:
            responses_text = "\n\n".join(
                f"[{i+1}] {resp}" for i, resp in enumerate(previous_responses)
            )
            prompt = f"""Question for the council:
{question}

Previous responses from other council members:
{responses_text}

This is round {round_number} of deliberation. Consider the other perspectives and either:
- Refine your position based on valid points raised
- Respectfully disagree with specific reasoning
- Add new insights not yet discussed
- Move toward consensus where appropriate

Provide your updated perspective."""

        return await self.client.generate(
            prompt=prompt,
            system_prompt=self.system_prompt,
            temperature=self.config.temperature,
        )


def create_default_agents() -> list[CouncilAgent]:
    """Create a default set of diverse council agents."""
    configs = [
        AgentConfig(model="claude-sonnet-4-20250514", role="analytical"),
        AgentConfig(model="gpt-4o", role="creative"),
        AgentConfig(model="gpt-4o-mini", role="skeptical"),
        AgentConfig(model="gemini-1.5-pro", role="pragmatic"),
        AgentConfig(model="claude-haiku-3-5-20241022", role="synthesizer"),
    ]
    return [CouncilAgent(config) for config in configs]
