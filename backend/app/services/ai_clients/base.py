"""Base AI client interface."""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import AsyncGenerator


@dataclass
class AIResponse:
    """Response from an AI model."""

    content: str
    model: str
    token_count: int | None = None
    response_time_ms: int | None = None
    finish_reason: str | None = None


@dataclass
class ModelCapabilities:
    """Capabilities and characteristics of an AI model."""

    name: str
    strengths: list[str]
    weaknesses: list[str]
    cost_per_1k_input: float
    cost_per_1k_output: float
    avg_response_time_ms: int
    max_context_tokens: int


class BaseAIClient(ABC):
    """Abstract base class for AI clients."""

    def __init__(self, api_key: str, model: str):
        self.api_key = api_key
        self.model = model

    @abstractmethod
    async def generate(
        self,
        prompt: str,
        system_prompt: str | None = None,
        temperature: float = 0.7,
        max_tokens: int = 4096,
    ) -> AIResponse:
        """Generate a response from the AI model."""
        pass

    @abstractmethod
    async def generate_stream(
        self,
        prompt: str,
        system_prompt: str | None = None,
        temperature: float = 0.7,
        max_tokens: int = 4096,
    ) -> AsyncGenerator[str, None]:
        """Generate a streaming response from the AI model."""
        pass

    @abstractmethod
    def get_capabilities(self) -> ModelCapabilities:
        """Get the capabilities of this model."""
        pass

    @property
    @abstractmethod
    def provider(self) -> str:
        """Get the provider name (e.g., 'anthropic', 'openai')."""
        pass
