"""Main optimizer orchestrator."""

import asyncio
import time
from dataclasses import dataclass, field
from typing import Any, Callable

from app.services.ai_clients import AIClientFactory, ModelType
from app.services.optimizer.monitor import QualityMonitor, VerificationResult
from app.services.optimizer.router import RoutingPlan, Subtask, TaskRouter
from app.services.optimizer.synthesizer import ResultSynthesizer, SubtaskOutput, SynthesizedResult


@dataclass
class SubtaskResult:
    """Result of executing a subtask."""

    subtask: Subtask
    output: str
    verification: VerificationResult
    token_count: int | None
    response_time_ms: int


@dataclass
class OptimizerConfig:
    """Configuration for the optimizer."""

    router_model: ModelType = "gpt-4o-mini"
    verifier_model: ModelType = "gpt-4o-mini"
    synthesizer_model: ModelType = "claude-sonnet-4-20250514"
    enable_verification: bool = True
    parallel_execution: bool = True


@dataclass
class OptimizerResult:
    """Full result of optimizer execution."""

    original_task: str
    routing_plan: RoutingPlan
    subtask_results: list[SubtaskResult]
    final_result: SynthesizedResult
    total_cost: float
    total_time_ms: int
    verifications: dict[str, VerificationResult] = field(default_factory=dict)


class Optimizer:
    """Orchestrates task routing and multi-model execution."""

    def __init__(self, config: OptimizerConfig | None = None):
        self.config = config or OptimizerConfig()
        self.router = TaskRouter(self.config.router_model)
        self.monitor = QualityMonitor(self.config.verifier_model)
        self.synthesizer = ResultSynthesizer(self.config.synthesizer_model)

    async def execute(
        self,
        task: str,
        on_subtask_complete: Callable[[SubtaskResult], None] | None = None,
    ) -> OptimizerResult:
        """Execute a task using optimized model routing."""
        start_time = time.perf_counter()

        # Step 1: Analyze and create routing plan
        routing_plan = await self.router.analyze_task(task)

        # Step 2: Execute subtasks
        subtask_results = await self._execute_subtasks(
            routing_plan.subtasks,
            on_subtask_complete,
        )

        # Step 3: Verify outputs (if enabled)
        verifications: dict[str, VerificationResult] = {}
        if self.config.enable_verification:
            for result in subtask_results:
                verifications[result.subtask.id] = result.verification

        # Step 4: Synthesize final result
        subtask_outputs = [
            SubtaskOutput(
                subtask_id=r.subtask.id,
                description=r.subtask.description,
                output=r.output,
                model=r.subtask.assigned_model,
                verification_score=r.verification.score,
            )
            for r in subtask_results
        ]
        final_result = await self.synthesizer.synthesize(task, subtask_outputs)

        # Calculate totals
        total_time_ms = int((time.perf_counter() - start_time) * 1000)
        total_cost = self._calculate_cost(subtask_results)

        return OptimizerResult(
            original_task=task,
            routing_plan=routing_plan,
            subtask_results=subtask_results,
            final_result=final_result,
            total_cost=total_cost,
            total_time_ms=total_time_ms,
            verifications=verifications,
        )

    async def _execute_subtasks(
        self,
        subtasks: list[Subtask],
        on_complete: Callable[[SubtaskResult], None] | None,
    ) -> list[SubtaskResult]:
        """Execute subtasks, respecting dependencies."""
        results: dict[str, SubtaskResult] = {}
        pending = {s.id: s for s in subtasks}

        while pending:
            # Find subtasks with satisfied dependencies
            ready = [
                s for s in pending.values()
                if all(dep in results for dep in s.dependencies)
            ]

            if not ready:
                # Circular dependency or invalid - just execute remaining
                ready = list(pending.values())

            # Execute ready subtasks
            if self.config.parallel_execution and len(ready) > 1:
                # Parallel execution
                tasks = [
                    self._execute_single_subtask(s, results)
                    for s in ready
                ]
                batch_results = await asyncio.gather(*tasks)
                for result in batch_results:
                    results[result.subtask.id] = result
                    del pending[result.subtask.id]
                    if on_complete:
                        on_complete(result)
            else:
                # Sequential execution
                for subtask in ready:
                    result = await self._execute_single_subtask(subtask, results)
                    results[result.subtask.id] = result
                    del pending[result.subtask.id]
                    if on_complete:
                        on_complete(result)

        # Return in original order
        return [results[s.id] for s in subtasks if s.id in results]

    async def _execute_single_subtask(
        self,
        subtask: Subtask,
        previous_results: dict[str, SubtaskResult],
    ) -> SubtaskResult:
        """Execute a single subtask."""
        start_time = time.perf_counter()

        # Build context from dependencies
        context = ""
        if subtask.dependencies:
            dep_outputs = [
                f"[{dep_id}]: {previous_results[dep_id].output[:500]}..."
                if len(previous_results[dep_id].output) > 500
                else f"[{dep_id}]: {previous_results[dep_id].output}"
                for dep_id in subtask.dependencies
                if dep_id in previous_results
            ]
            if dep_outputs:
                context = "\n\nContext from previous subtasks:\n" + "\n".join(dep_outputs)

        prompt = f"""Complete this subtask:

{subtask.description}{context}

Provide a thorough, high-quality response."""

        client = AIClientFactory.get_client(subtask.assigned_model)
        response = await client.generate(
            prompt=prompt,
            temperature=0.5,
        )

        elapsed_ms = int((time.perf_counter() - start_time) * 1000)

        # Verify if enabled
        capabilities = client.get_capabilities()
        verification = await self.monitor.verify_output(
            subtask_description=subtask.description,
            output=response.content,
            executor_model=subtask.assigned_model,
            executor_weaknesses=capabilities.weaknesses,
        )
        verification.subtask_id = subtask.id

        return SubtaskResult(
            subtask=subtask,
            output=response.content,
            verification=verification,
            token_count=response.token_count,
            response_time_ms=elapsed_ms,
        )

    def _calculate_cost(self, results: list[SubtaskResult]) -> float:
        """Calculate total cost of execution."""
        total = 0.0
        for result in results:
            client = AIClientFactory.get_client(result.subtask.assigned_model)
            caps = client.get_capabilities()
            if result.token_count:
                # Estimate input/output split as 40/60
                input_tokens = result.token_count * 0.4
                output_tokens = result.token_count * 0.6
                total += (input_tokens * caps.cost_per_1k_input / 1000)
                total += (output_tokens * caps.cost_per_1k_output / 1000)
        return total
