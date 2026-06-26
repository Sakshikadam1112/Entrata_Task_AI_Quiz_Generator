"""Groq AI service for structured quiz generation."""

import asyncio
from typing import Any, Protocol

import httpx
from fastapi import status

from app.core.config import settings
from app.core.logging import app_logger, error_logger
from app.exceptions.ai_exceptions import GroqAPIException, QuizGenerationException
from app.schemas.ai import GeneratedQuizResponse
from app.services.ai.json_validator import GeneratedQuizValidator
from app.services.ai.prompt_builder import QuizPromptBuilder
from app.services.ai.response_parser import AIResponseParser

MAX_RETRIES = 3


class AsyncHTTPClient(Protocol):
    """Minimal async HTTP client protocol for test doubles."""

    async def post(
        self,
        url: str,
        *,
        headers: dict[str, str],
        json: dict[str, Any],
    ) -> httpx.Response:
        """Send a POST request."""


class GroqQuizService:
    """Reusable service for generating quizzes with Groq."""

    def __init__(
        self,
        http_client: AsyncHTTPClient | None = None,
        prompt_builder: QuizPromptBuilder | None = None,
        response_parser: AIResponseParser | None = None,
        validator: GeneratedQuizValidator | None = None,
    ) -> None:
        self._owns_http_client = http_client is None
        self._http_client = http_client or httpx.AsyncClient(timeout=settings.groq_timeout)
        self._prompt_builder = prompt_builder or QuizPromptBuilder()
        self._response_parser = response_parser or AIResponseParser()
        self._validator = validator or GeneratedQuizValidator()

    async def generate_quiz(self, topic: str, context: str | None = None) -> GeneratedQuizResponse:
        """Generate a structured quiz for a topic using Groq."""
        prompt = self._prompt_builder.build(topic=topic, context=context)
        last_error: Exception | None = None

        for attempt in range(1, MAX_RETRIES + 1):
            try:
                app_logger.info("Calling Groq quiz generation API, attempt %s", attempt)
                raw_content = await self._call_groq(prompt)
                parsed_response = self._response_parser.parse(raw_content)
                return self._validator.validate(parsed_response)
            except (GroqAPIException, QuizGenerationException) as exc:
                last_error = exc
                if attempt == MAX_RETRIES:
                    break
                await self._sleep_before_retry(attempt)
            except Exception as exc:
                last_error = exc
                error_logger.warning("Quiz generation attempt %s failed: %s", attempt, exc)
                if attempt == MAX_RETRIES:
                    break
                await self._sleep_before_retry(attempt)

        raise QuizGenerationException(
            "Failed to generate quiz after retries",
            status_code=status.HTTP_502_BAD_GATEWAY,
        ) from last_error

    async def close(self) -> None:
        """Close the underlying HTTP client when owned by this service."""
        if self._owns_http_client and isinstance(self._http_client, httpx.AsyncClient):
            await self._http_client.aclose()

    async def _call_groq(self, prompt: str) -> str:
        """Send the prompt to Groq and return assistant message content."""
        if not settings.groq_api_key:
            raise GroqAPIException(
                "GROQ_API_KEY is not configured",
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

        payload = {
            "model": settings.groq_model,
            "temperature": settings.groq_temperature,
            "max_tokens": settings.groq_max_tokens,
            "messages": [
                {
                    "role": "system",
                    "content": "You are a precise quiz generator that returns valid JSON only.",
                },
                {"role": "user", "content": prompt},
            ],
            "response_format": {"type": "json_object"},
        }
        headers = {
            "Authorization": f"Bearer {settings.groq_api_key}",
            "Content-Type": "application/json",
        }

        try:
            response = await self._http_client.post(
                settings.groq_api_url,
                headers=headers,
                json=payload,
            )
            response.raise_for_status()
        except httpx.TimeoutException as exc:
            error_logger.warning("Groq API timeout")
            raise GroqAPIException(
                "Groq API request timed out",
                status_code=status.HTTP_504_GATEWAY_TIMEOUT,
            ) from exc
        except httpx.HTTPStatusError as exc:
            if exc.response.status_code == status.HTTP_429_TOO_MANY_REQUESTS:
                error_logger.warning("Groq API rate limit response")
                raise GroqAPIException(
                    "Groq API rate limit exceeded",
                    status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                ) from exc
            error_logger.warning("Groq API HTTP error: %s", exc.response.status_code)
            raise GroqAPIException(
                "Groq API request failed",
                status_code=status.HTTP_502_BAD_GATEWAY,
            ) from exc
        except httpx.HTTPError as exc:
            error_logger.warning("Groq API request error: %s", exc)
            raise GroqAPIException(
                "Groq API request failed",
                status_code=status.HTTP_502_BAD_GATEWAY,
            ) from exc

        response_payload = response.json()
        return self._response_parser.get_message_content(response_payload)

    @staticmethod
    async def _sleep_before_retry(attempt: int) -> None:
        """Sleep with exponential backoff before retrying."""
        delay_seconds = 2 ** (attempt - 1)
        app_logger.info("Retrying Groq quiz generation in %s seconds", delay_seconds)
        await asyncio.sleep(delay_seconds)


_groq_quiz_service: GroqQuizService | None = None


def get_groq_quiz_service() -> GroqQuizService:
    """Return a singleton Groq quiz service instance."""
    global _groq_quiz_service
    if _groq_quiz_service is None:
        _groq_quiz_service = GroqQuizService()
    return _groq_quiz_service
