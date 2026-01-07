"""AI client factory."""

from typing import Literal

from app.config import settings
from app.services.ai_clients.base import BaseAIClient
from app.services.ai_clients.claude import ClaudeClient
from app.services.ai_clients.gemini import GeminiClient
from app.services.ai_clients.openai_client import OpenAIClient


ModelType = Literal[
    "claude-sonnet-4-20250514",
    "claude-haiku-3-5-20241022",
    "gpt-4o",
    "gpt-4o-mini",
    "gemini-1.5-pro",
    "gemini-1.5-flash",
]

# Model to provider mapping
MODEL_PROVIDERS: dict[str, str] = {
    "claude-sonnet-4-20250514": "anthropic",
    "claude-haiku-3-5-20241022": "anthropic",
    "gpt-4o": "openai",
    "gpt-4o-mini": "openai",
    "gemini-1.5-pro": "google",
    "gemini-1.5-flash": "google",
}


class AIClientFactory:
    """Factory for creating AI clients."""

    _clients: dict[str, BaseAIClient] = {}

    @classmethod
    def get_client(cls, model: ModelType) -> BaseAIClient:
        """Get or create an AI client for the specified model."""
        if model in cls._clients:
            return cls._clients[model]

        provider = MODEL_PROVIDERS.get(model)
        if not provider:
            raise ValueError(f"Unknown model: {model}")

        client = cls._create_client(provider, model)
        cls._clients[model] = client
        return client

    @classmethod
    def _create_client(cls, provider: str, model: str) -> BaseAIClient:
        """Create a new AI client for the given provider and model."""
        if provider == "anthropic":
            if not settings.anthropic_api_key:
                raise ValueError("ANTHROPIC_API_KEY is not configured")
            return ClaudeClient(api_key=settings.anthropic_api_key, model=model)

        elif provider == "openai":
            if not settings.openai_api_key:
                raise ValueError("OPENAI_API_KEY is not configured")
            return OpenAIClient(api_key=settings.openai_api_key, model=model)

        elif provider == "google":
            if not settings.google_api_key:
                raise ValueError("GOOGLE_API_KEY is not configured")
            return GeminiClient(api_key=settings.google_api_key, model=model)

        else:
            raise ValueError(f"Unknown provider: {provider}")

    @classmethod
    def get_available_models(cls) -> list[str]:
        """Get list of all available models."""
        available = []
        for model, provider in MODEL_PROVIDERS.items():
            if provider == "anthropic" and settings.anthropic_api_key:
                available.append(model)
            elif provider == "openai" and settings.openai_api_key:
                available.append(model)
            elif provider == "google" and settings.google_api_key:
                available.append(model)
        return available

    @classmethod
    def clear_cache(cls) -> None:
        """Clear the client cache."""
        cls._clients.clear()
