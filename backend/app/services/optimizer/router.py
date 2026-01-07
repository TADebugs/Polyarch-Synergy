"""Task router for optimizer mode."""

from dataclasses import dataclass
from typing import Literal

from app.services.ai_clients import AIClientFactory, ModelType


TaskType = Literal[
    "reasoning",
    "creative",
    "coding",
    "analysis",
    "simple",
    "general",
]


@dataclass
class Subtask:
    """A subtask derived from the main task."""

    id: str
    description: str
    task_type: TaskType
    assigned_model: ModelType
    reasoning: str
    dependencies: list[str]  # IDs of subtasks this depends on


@dataclass
class RoutingPlan:
    """A plan for routing a task to appropriate models."""

    original_task: str
    subtasks: list[Subtask]
    estimated_cost: float
    estimated_time_ms: int


# Model strengths mapping
MODEL_STRENGTHS: dict[ModelType, list[TaskType]] = {
    "claude-sonnet-4-20250514": ["reasoning", "coding", "analysis"],
    "claude-haiku-3-5-20241022": ["simple", "general"],
    "gpt-4o": ["creative", "general", "analysis"],
    "gpt-4o-mini": ["simple", "general"],
    "gemini-1.5-pro": ["analysis", "general"],
    "gemini-1.5-flash": ["simple", "general"],
}

# Cost per 1k tokens (input + output average)
MODEL_COSTS: dict[ModelType, float] = {
    "claude-sonnet-4-20250514": 0.009,
    "claude-haiku-3-5-20241022": 0.0024,
    "gpt-4o": 0.00625,
    "gpt-4o-mini": 0.000375,
    "gemini-1.5-pro": 0.003125,
    "gemini-1.5-flash": 0.0001875,
}


class TaskRouter:
    """Routes tasks to the most appropriate models."""

    def __init__(self, analyzer_model: ModelType = "gpt-4o-mini"):
        self.analyzer_model = analyzer_model
        self.client = AIClientFactory.get_client(analyzer_model)

    async def analyze_task(self, task: str) -> RoutingPlan:
        """Analyze a task and create a routing plan."""
        prompt = f"""Analyze this task and break it down into subtasks.
For each subtask, determine the best type of AI capability needed.

Task: {task}

Available task types:
- reasoning: Complex logical analysis, multi-step thinking
- creative: Creative writing, brainstorming, novel ideas
- coding: Code generation, debugging, technical implementation
- analysis: Data analysis, pattern recognition, summarization
- simple: Quick factual answers, simple transformations
- general: Mixed or unclear requirements

Respond in this exact format (use | as separator):
SUBTASK|description|type|dependencies

Where:
- SUBTASK is a number (1, 2, 3...)
- description is what needs to be done
- type is one of the task types above
- dependencies is comma-separated subtask numbers this depends on (or "none")

Example:
1|Analyze the code structure|analysis|none
2|Identify potential bugs|reasoning|1
3|Write fix suggestions|coding|2

Now analyze the task:"""

        response = await self.client.generate(
            prompt=prompt,
            temperature=0.3,
            max_tokens=1000,
        )

        return self._parse_routing_plan(task, response.content)

    def _parse_routing_plan(self, original_task: str, analysis: str) -> RoutingPlan:
        """Parse the analysis response into a routing plan."""
        subtasks: list[Subtask] = []
        total_cost = 0.0
        total_time = 0

        for line in analysis.strip().split("\n"):
            line = line.strip()
            if not line or "|" not in line:
                continue

            parts = line.split("|")
            if len(parts) < 3:
                continue

            try:
                subtask_id = parts[0].strip()
                description = parts[1].strip()
                task_type = parts[2].strip().lower()
                dependencies = []
                if len(parts) > 3 and parts[3].strip().lower() != "none":
                    dependencies = [d.strip() for d in parts[3].split(",")]

                # Validate task type
                if task_type not in ["reasoning", "creative", "coding", "analysis", "simple", "general"]:
                    task_type = "general"

                # Select best model for this task type
                assigned_model = self._select_model(task_type)  # type: ignore

                subtasks.append(
                    Subtask(
                        id=subtask_id,
                        description=description,
                        task_type=task_type,  # type: ignore
                        assigned_model=assigned_model,
                        reasoning=f"Selected {assigned_model} for {task_type} task",
                        dependencies=dependencies,
                    )
                )

                # Estimate costs
                total_cost += MODEL_COSTS.get(assigned_model, 0.005) * 2  # ~2k tokens per subtask
                total_time += 2000  # ~2 seconds per subtask

            except (ValueError, IndexError):
                continue

        # If no subtasks parsed, create a single general task
        if not subtasks:
            assigned_model = self._select_model("general")
            subtasks.append(
                Subtask(
                    id="1",
                    description=original_task,
                    task_type="general",
                    assigned_model=assigned_model,
                    reasoning="Fallback to general task handling",
                    dependencies=[],
                )
            )
            total_cost = MODEL_COSTS.get(assigned_model, 0.005) * 2
            total_time = 3000

        return RoutingPlan(
            original_task=original_task,
            subtasks=subtasks,
            estimated_cost=total_cost,
            estimated_time_ms=total_time,
        )

    def _select_model(self, task_type: TaskType) -> ModelType:
        """Select the best model for a given task type."""
        # Find models that list this task type as a strength
        candidates: list[tuple[ModelType, float]] = []
        for model, strengths in MODEL_STRENGTHS.items():
            if task_type in strengths:
                cost = MODEL_COSTS.get(model, 999)
                candidates.append((model, cost))

        if not candidates:
            # Default to gpt-4o for unknown task types
            return "gpt-4o"

        # Sort by cost and return cheapest that handles this well
        candidates.sort(key=lambda x: x[1])

        # For complex tasks, prefer capability over cost
        if task_type in ["reasoning", "coding"]:
            # Prefer Claude Sonnet for these
            for model, _ in candidates:
                if model == "claude-sonnet-4-20250514":
                    return model
            return candidates[0][0]

        # For simple tasks, prefer cheapest
        return candidates[0][0]
