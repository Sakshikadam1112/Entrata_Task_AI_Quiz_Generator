"""Custom exceptions for AI quiz generation."""

from app.exceptions.base_exception import APIException


class GroqAPIException(APIException):
    """Raised when the Groq API request fails."""


class InvalidAIResponseException(APIException):
    """Raised when the AI response does not match quiz requirements."""


class JSONParsingException(APIException):
    """Raised when the AI response cannot be parsed as JSON."""


class QuizGenerationException(APIException):
    """Raised when quiz generation fails after retries."""
