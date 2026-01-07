"""Anthropic Claude AI client."""

import time
from typing import AsyncGenerator

import anthropic

from app.services.ai_clients.base import AIResponse, BaseAIClient, ModelCapabilities


class ClaudeClient(BaseAIClient):
    """Client for Anthropic's Claude models."""

    MODEL_CONFIGS = {
        "claude-sonnet-4-20250514": ModelCapabilities(
            name="claude-sonnet-4-20250514",
            strengths=["reasoning", "code", "analysis", "long_context", "instruction_following"],
            weaknesses=["speed", "cost"],
            cost_per_1k_input=0.003,
            cost_per_1k_output=0.015,
            avg_response_time_ms=3500,
            max_context_tokens=200000,
        ),
        "claude-haiku-3-5-20241022": ModelCapabilities(
            name="claude-haiku-3-5-20241022",
            strengths=["speed", "cost", "simple_tasks"],
            weaknesses=["complex_reasoning", "depth"],
            cost_per_1k_input=0.0008,
            cost_per_1k_output=0.004,
            avg_response_time_ms=1000,
            max_context_tokens=200000,
        ),
    }

    def __init__(self, api_key: str, model: str = "claude-sonnet-4-20250514"):
        super().__init__(api_key, model)
        self.client = anthropic.AsyncAnthropic(api_key=api_key)

    @property
    def provider(self) -> str:
        return "anthropic"

    def get_capabilities(self) -> ModelCapabilities:
        if self.model in self.MODEL_CONFIGS:
            return self.MODEL_CONFIGS[self.model]
        # Default to sonnet config for unknown models
        return self.MODEL_CONFIGS["claude-sonnet-4-20250514"]

    async def generate(
        self,
        prompt: str,
        system_prompt: str | None = None,
        temperature: float = 0.7,
        max_tokens: int = 4096,
    ) -> AIResponse:
        """Generate a response from Claude."""
        start_time = time.perf_counter()

        kwargs = {
            "model": self.model,
            "max_tokens": max_tokens,
            "temperature": temperature,
            "messages": [{"role": "user", "content": prompt}],
        }
        if system_prompt:
            kwargs["system"] = system_prompt

        response = await self.client.messages.create(**kwargs)

        elapsed_ms = int((time.perf_counter() - start_time) * 1000)

        return AIResponse(
            content=response.content[0].text,
            model=self.model,
            token_count=response.usage.input_tokens + response.usage.output_tokens,
            response_time_ms=elapsed_ms,
            finish_reason=response.stop_reason,
        )

    async def generate_stream(
        self,
        prompt: str,
        system_prompt: str | None = None,
        temperature: float = 0.7,
        max_tokens: int = 4096,
    ) -> AsyncGenerator[str, None]:
        """Generate a streaming response from Claude."""
        kwargs = {
            "model": self.model,
            "max_tokens": max_tokens,
            "temperature": temperature,
            "messages": [{"role": "user", "content": prompt}],
        }
        if system_prompt:
            kwargs["system"] = system_prompt

        async with self.client.messages.stream(**kwargs) as stream:
            async for text in stream.text_stream:
                yield text
