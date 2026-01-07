"""Quality monitor for optimizer mode."""

from dataclasses import dataclass

from app.services.ai_clients import AIClientFactory, ModelType


@dataclass
class VerificationResult:
    """Result of verifying a subtask execution."""

    subtask_id: str
    passed: bool
    score: float  # 0-1
    issues: list[str]
    suggestions: list[str]


class QualityMonitor:
    """Monitors and verifies the quality of subtask outputs."""

    def __init__(self, verifier_model: ModelType = "gpt-4o-mini"):
        self.verifier_model = verifier_model
        self.client = AIClientFactory.get_client(verifier_model)

    async def verify_output(
        self,
        subtask_description: str,
        output: str,
        executor_model: ModelType,
        executor_weaknesses: list[str],
    ) -> VerificationResult:
        """Verify the quality of a subtask output."""
        weaknesses_text = ", ".join(executor_weaknesses) if executor_weaknesses else "none known"

        prompt = f"""Verify the quality of this AI output.

Subtask: {subtask_description}
Executor model weaknesses: {weaknesses_text}

Output to verify:
---
{output[:3000]}
---

Evaluate for:
1. Correctness: Does it accurately address the subtask?
2. Completeness: Is anything missing?
3. Clarity: Is it well-organized and clear?
4. Known weakness check: Does it show signs of the executor's known weaknesses?

Respond in this exact format:
PASSED: [yes/no]
SCORE: [0.0-1.0]
ISSUES: [comma-separated list, or "none"]
SUGGESTIONS: [comma-separated improvements, or "none"]"""

        response = await self.client.generate(
            prompt=prompt,
            temperature=0.2,
            max_tokens=500,
        )

        return self._parse_verification(response.content, "1")

    async def verify_batch(
        self,
        subtasks: list[tuple[str, str, str, ModelType, list[str]]],
    ) -> list[VerificationResult]:
        """Verify multiple outputs."""
        results = []
        for subtask_id, description, output, model, weaknesses in subtasks:
            result = await self.verify_output(description, output, model, weaknesses)
            result.subtask_id = subtask_id
            results.append(result)
        return results

    def _parse_verification(self, content: str, subtask_id: str) -> VerificationResult:
        """Parse verification response."""
        passed = True
        score = 0.7
        issues: list[str] = []
        suggestions: list[str] = []

        for line in content.strip().split("\n"):
            line = line.strip()
            if line.startswith("PASSED:"):
                passed_text = line.replace("PASSED:", "").strip().lower()
                passed = passed_text in ("yes", "true", "1")
            elif line.startswith("SCORE:"):
                try:
                    score = float(line.replace("SCORE:", "").strip())
                    score = max(0.0, min(1.0, score))
                except ValueError:
                    score = 0.5 if not passed else 0.8
            elif line.startswith("ISSUES:"):
                issues_text = line.replace("ISSUES:", "").strip()
                if issues_text.lower() != "none":
                    issues = [i.strip() for i in issues_text.split(",") if i.strip()]
            elif line.startswith("SUGGESTIONS:"):
                suggestions_text = line.replace("SUGGESTIONS:", "").strip()
                if suggestions_text.lower() != "none":
                    suggestions = [s.strip() for s in suggestions_text.split(",") if s.strip()]

        return VerificationResult(
            subtask_id=subtask_id,
            passed=passed,
            score=score,
            issues=issues,
            suggestions=suggestions,
        )
