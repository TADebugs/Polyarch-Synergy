"""Response anonymizer for council mode."""

import re
from dataclasses import dataclass


@dataclass
class AnonymizedResponse:
    """An anonymized response from a council agent."""

    agent_id: str  # e.g., "Agent A", "Agent B"
    content: str
    original_model: str  # Hidden from other agents, visible in final results


class ResponseAnonymizer:
    """Anonymizes responses to remove model-identifying information."""

    # Patterns that might reveal model identity
    MODEL_IDENTIFIERS = [
        r"\b(Claude|Anthropic)\b",
        r"\b(GPT|OpenAI|ChatGPT)\b",
        r"\b(Gemini|Google|Bard)\b",
        r"\bAs an AI (language model|assistant)\b",
        r"\bI('m| am) (Claude|GPT|Gemini)\b",
    ]

    # Phrases to replace
    REPLACEMENTS = {
        r"As Claude": "As an AI assistant",
        r"As GPT": "As an AI assistant",
        r"As Gemini": "As an AI assistant",
        r"I'm Claude": "I'm an AI assistant",
        r"I'm GPT": "I'm an AI assistant",
        r"I'm Gemini": "I'm an AI assistant",
        r"I am Claude": "I am an AI assistant",
        r"I am GPT": "I am an AI assistant",
        r"I am Gemini": "I am an AI assistant",
    }

    AGENT_LABELS = ["Agent A", "Agent B", "Agent C", "Agent D", "Agent E"]

    def __init__(self):
        self._agent_mapping: dict[str, str] = {}
        self._next_agent_index = 0

    def reset(self) -> None:
        """Reset the anonymizer state for a new round."""
        self._agent_mapping.clear()
        self._next_agent_index = 0

    def anonymize(self, content: str, model_name: str) -> AnonymizedResponse:
        """Anonymize a response, removing model-identifying information."""
        # Get or assign agent ID
        if model_name not in self._agent_mapping:
            if self._next_agent_index >= len(self.AGENT_LABELS):
                agent_id = f"Agent {self._next_agent_index + 1}"
            else:
                agent_id = self.AGENT_LABELS[self._next_agent_index]
            self._agent_mapping[model_name] = agent_id
            self._next_agent_index += 1

        agent_id = self._agent_mapping[model_name]

        # Apply replacements
        anonymized_content = content
        for pattern, replacement in self.REPLACEMENTS.items():
            anonymized_content = re.sub(pattern, replacement, anonymized_content, flags=re.IGNORECASE)

        # Remove any remaining model identifiers
        for pattern in self.MODEL_IDENTIFIERS:
            anonymized_content = re.sub(pattern, "[AI]", anonymized_content, flags=re.IGNORECASE)

        return AnonymizedResponse(
            agent_id=agent_id,
            content=anonymized_content,
            original_model=model_name,
        )

    def get_agent_id(self, model_name: str) -> str | None:
        """Get the agent ID for a model, if assigned."""
        return self._agent_mapping.get(model_name)

    def get_model_mapping(self) -> dict[str, str]:
        """Get the full agent ID to model mapping (for final results)."""
        return {v: k for k, v in self._agent_mapping.items()}
