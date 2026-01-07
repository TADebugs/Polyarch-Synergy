"""Google Gemini AI client."""

import time
from typing import AsyncGenerator

import google.generativeai as genai

from app.services.ai_clients.base import AIResponse, BaseAIClient, ModelCapabilities


class GeminiClient(BaseAIClient):
    """Client for Google's Gemini models."""

    MODEL_CONFIGS = {
        "gemini-1.5-pro": ModelCapabilities(
            name="gemini-1.5-pro",
            strengths=["speed", "multimodal", "long_context", "free_tier"],
            weaknesses=["reasoning", "consistency"],
            cost_per_1k_input=0.00125,
            cost_per_1k_output=0.005,
            avg_response_time_ms=1500,
            max_context_tokens=1000000,
        ),
        "gemini-1.5-flash": ModelCapabilities(
            name="gemini-1.5-flash",
            strengths=["speed", "cost", "multimodal"],
            weaknesses=["complex_reasoning", "depth"],
            cost_per_1k_input=0.000075,
            cost_per_1k_output=0.0003,
            avg_response_time_ms=800,
            max_context_tokens=1000000,
        ),
    }

    def __init__(self, api_key: str, model: str = "gemini-1.5-pro"):
        super().__init__(api_key, model)
        genai.configure(api_key=api_key)
        self._model = genai.GenerativeModel(model)

    @property
    def provider(self) -> str:
        return "google"

    def get_capabilities(self) -> ModelCapabilities:
        if self.model in self.MODEL_CONFIGS:
            return self.MODEL_CONFIGS[self.model]
        return self.MODEL_CONFIGS["gemini-1.5-pro"]

    async def generate(
        self,
        prompt: str,
        system_prompt: str | None = None,
        temperature: float = 0.7,
        max_tokens: int = 4096,
    ) -> AIResponse:
        """Generate a response from Gemini."""
        start_time = time.perf_counter()

        # Combine system prompt with user prompt if provided
        full_prompt = prompt
        if system_prompt:
            full_prompt = f"{system_prompt}\n\n{prompt}"

        generation_config = genai.GenerationConfig(
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

        response = await self._model.generate_content_async(
            full_prompt,
            generation_config=generation_config,
        )

        elapsed_ms = int((time.perf_counter() - start_time) * 1000)

        # Extract token count if available
        token_count = None
        if hasattr(response, "usage_metadata") and response.usage_metadata:
            token_count = (
                response.usage_metadata.prompt_token_count
                + response.usage_metadata.candidates_token_count
            )

        return AIResponse(
            content=response.text,
            model=self.model,
            token_count=token_count,
            response_time_ms=elapsed_ms,
            finish_reason="stop",
        )

    async def generate_stream(
        self,
        prompt: str,
        system_prompt: str | None = None,
        temperature: float = 0.7,
        max_tokens: int = 4096,
    ) -> AsyncGenerator[str, None]:
        """Generate a streaming response from Gemini."""
        full_prompt = prompt
        if system_prompt:
            full_prompt = f"{system_prompt}\n\n{prompt}"

        generation_config = genai.GenerationConfig(
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

        response = await self._model.generate_content_async(
            full_prompt,
            generation_config=generation_config,
            stream=True,
        )

        async for chunk in response:
            if chunk.text:
                yield chunk.text
