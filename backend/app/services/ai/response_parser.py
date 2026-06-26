"""Utilities for parsing raw AI responses into structured schemas."""

import json
import re
from typing import Any

from fastapi import status
from pydantic import ValidationError

from app.core.logging import error_logger
from app.exceptions.ai_exceptions import JSONParsingException
from app.schemas.ai import GeneratedQuizResponse


class AIResponseParser:
    """Parse Groq response text into a generated quiz schema."""

    def parse(self, raw_response: str) -> GeneratedQuizResponse:
        """Parse raw model output as a GeneratedQuizResponse."""
        try:
            cleaned_response = self._strip_markdown_code_blocks(raw_response)
            json_text = self._extract_json_object(cleaned_response)
            payload = json.loads(json_text)
            return GeneratedQuizResponse.model_validate(payload)
        except json.JSONDecodeError as exc:
            error_logger.warning("AI response JSON decoding failed: %s", exc)
            raise JSONParsingException(
                "AI response was not valid JSON",
                status_code=status.HTTP_502_BAD_GATEWAY,
            ) from exc
        except ValidationError as exc:
            error_logger.warning("AI response schema validation failed: %s", exc)
            raise JSONParsingException(
                "AI response did not match the expected JSON schema",
                status_code=status.HTTP_502_BAD_GATEWAY,
                errors=exc.errors(),
            ) from exc

    @staticmethod
    def _strip_markdown_code_blocks(value: str) -> str:
        """Remove markdown code fences from model output."""
        stripped = value.strip()
        stripped = re.sub(r"^```(?:json)?\s*", "", stripped, flags=re.IGNORECASE)
        stripped = re.sub(r"\s*```$", "", stripped)
        return stripped.strip()

    @staticmethod
    def _extract_json_object(value: str) -> str:
        """Extract the first complete JSON object from text."""
        start = value.find("{")
        end = value.rfind("}")
        if start == -1 or end == -1 or end <= start:
            raise JSONParsingException(
                "AI response did not contain a JSON object",
                status_code=status.HTTP_502_BAD_GATEWAY,
            )
        return value[start : end + 1]

    @staticmethod
    def get_message_content(response_payload: dict[str, Any]) -> str:
        """Extract assistant message content from a Groq chat completion payload."""
        try:
            content = response_payload["choices"][0]["message"]["content"]
        except (KeyError, IndexError, TypeError) as exc:
            raise JSONParsingException(
                "Groq response did not contain message content",
                status_code=status.HTTP_502_BAD_GATEWAY,
            ) from exc

        if not isinstance(content, str) or not content.strip():
            raise JSONParsingException(
                "Groq response message content was empty",
                status_code=status.HTTP_502_BAD_GATEWAY,
            )
        return content
