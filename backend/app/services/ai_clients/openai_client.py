"""OpenAI GPT AI client."""

import time
from typing import AsyncGenerator

import openai

from app.services.ai_clients.base import AIResponse, BaseAIClient, ModelCapabilities


class OpenAIClient(BaseAIClient):
    """Client for OpenAI's GPT models."""

    MODEL_CONFIGS = {
        "gpt-4o": ModelCapabilities(
            name="gpt-4o",
            strengths=["creativity", "general", "multimodal", "instruction_following"],
            weaknesses=["verbosity", "cost"],
            cost_per_1k_input=0.0025,
            cost_per_1k_output=0.01,
            avg_response_time_ms=2800,
            max_context_tokens=128000,
        ),
        "gpt-4o-mini": ModelCapabilities(
            name="gpt-4o-mini",
            strengths=["speed", "cost", "json_mode", "simple_tasks"],
            weaknesses=["complex_reasoning", "depth"],
            cost_per_1k_input=0.00015,
            cost_per_1k_output=0.0006,
            avg_response_time_ms=1200,
            max_context_tokens=128000,
        ),
    }

    def __init__(self, api_key: str, model: str = "gpt-4o"):
        super().__init__(api_key, model)
        self.client = openai.AsyncOpenAI(api_key=api_key)

    @property
    def provider(self) -> str:
        return "openai"

    def get_capabilities(self) -> ModelCapabilities:
        if self.model in self.MODEL_CONFIGS:
            return self.MODEL_CONFIGS[self.model]
        return self.MODEL_CONFIGS["gpt-4o"]

    async def generate(
        self,
        prompt: str,
        system_prompt: str | None = None,
        temperature: float = 0.7,
        max_tokens: int = 4096,
    ) -> AIResponse:
        """Generate a response from GPT."""
        start_time = time.perf_counter()

        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": prompt})

        response = await self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=temperature,
            max_tokens=max_tokens,
        )

        elapsed_ms = int((time.perf_counter() - start_time) * 1000)

        return AIResponse(
            content=response.choices[0].message.content or "",
            model=self.model,
            token_count=response.usage.total_tokens if response.usage else None,
            response_time_ms=elapsed_ms,
            finish_reason=response.choices[0].finish_reason,
        )

    async def generate_stream(
        self,
        prompt: str,
        system_prompt: str | None = None,
        temperature: float = 0.7,
        max_tokens: int = 4096,
    ) -> AsyncGenerator[str, None]:
        """Generate a streaming response from GPT."""
        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": prompt})

        stream = await self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=temperature,
            max_tokens=max_tokens,
            stream=True,
        )

        async for chunk in stream:
            if chunk.choices and chunk.choices[0].delta.content:
                yield chunk.choices[0].delta.content
