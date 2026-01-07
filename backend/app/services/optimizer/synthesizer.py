"""Result synthesizer for optimizer mode."""

from dataclasses import dataclass

from app.services.ai_clients import AIClientFactory, ModelType


@dataclass
class SubtaskOutput:
    """Output from a completed subtask."""

    subtask_id: str
    description: str
    output: str
    model: ModelType
    verification_score: float


@dataclass
class SynthesizedResult:
    """Final synthesized result from all subtask outputs."""

    final_output: str
    summary: str
    quality_score: float
    models_used: list[ModelType]


class ResultSynthesizer:
    """Synthesizes results from multiple subtasks into a coherent output."""

    def __init__(self, synthesizer_model: ModelType = "claude-sonnet-4-20250514"):
        self.synthesizer_model = synthesizer_model
        self.client = AIClientFactory.get_client(synthesizer_model)

    async def synthesize(
        self,
        original_task: str,
        subtask_outputs: list[SubtaskOutput],
    ) -> SynthesizedResult:
        """Synthesize all subtask outputs into a final result."""
        if len(subtask_outputs) == 1:
            # Single subtask - just format the output
            output = subtask_outputs[0]
            return SynthesizedResult(
                final_output=output.output,
                summary=f"Task completed by {output.model}",
                quality_score=output.verification_score,
                models_used=[output.model],
            )

        # Multiple subtasks - synthesize them
        outputs_text = "\n\n".join(
            f"--- Subtask {o.subtask_id}: {o.description} ---\n{o.output}"
            for o in subtask_outputs
        )

        prompt = f"""Synthesize these subtask outputs into a coherent final response.

Original Task: {original_task}

Subtask Outputs:
{outputs_text}

Create a unified, coherent response that:
1. Integrates all subtask outputs naturally
2. Removes redundancy
3. Maintains logical flow
4. Presents a complete answer to the original task

Provide:
1. The synthesized final output
2. A brief summary of what was accomplished
3. An overall quality assessment (0-1)

Format:
OUTPUT:
[Your synthesized response]

SUMMARY: [Brief summary]
QUALITY: [0.0-1.0]"""

        response = await self.client.generate(
            prompt=prompt,
            temperature=0.4,
            max_tokens=4000,
        )

        return self._parse_synthesis(
            response.content,
            [o.model for o in subtask_outputs],
            sum(o.verification_score for o in subtask_outputs) / len(subtask_outputs),
        )

    def _parse_synthesis(
        self,
        content: str,
        models_used: list[ModelType],
        avg_score: float,
    ) -> SynthesizedResult:
        """Parse synthesis response."""
        lines = content.split("\n")
        output_lines: list[str] = []
        summary = ""
        quality = avg_score
        in_output = False

        for line in lines:
            if line.strip().startswith("OUTPUT:"):
                in_output = True
                continue
            elif line.strip().startswith("SUMMARY:"):
                in_output = False
                summary = line.replace("SUMMARY:", "").strip()
            elif line.strip().startswith("QUALITY:"):
                try:
                    quality = float(line.replace("QUALITY:", "").strip())
                    quality = max(0.0, min(1.0, quality))
                except ValueError:
                    pass
            elif in_output:
                output_lines.append(line)

        final_output = "\n".join(output_lines).strip()
        if not final_output:
            final_output = content  # Fallback to full content

        return SynthesizedResult(
            final_output=final_output,
            summary=summary or "Task completed using multiple models",
            quality_score=quality,
            models_used=list(set(models_used)),
        )
