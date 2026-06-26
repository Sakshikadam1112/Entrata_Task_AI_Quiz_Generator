"""Custom exceptions for Wikipedia retrieval."""

from app.exceptions.base_exception import APIException


class WikipediaException(APIException):
    """Base exception for Wikipedia retrieval failures."""


class WikipediaPageNotFoundException(WikipediaException):
    """Raised when no relevant Wikipedia page can be found."""


class WikipediaRateLimitException(WikipediaException):
    """Raised when Wikipedia returns a rate-limit response."""


class WikipediaTimeoutException(WikipediaException):
    """Raised when a Wikipedia request times out."""
