"""Custom exception types for standardized API failures."""

from typing import Any


class APIException(Exception):
    """Base exception for expected API errors."""

    def __init__(
        self,
        message: str,
        status_code: int = 400,
        errors: list[Any] | None = None,
        headers: dict[str, str] | None = None,
    ) -> None:
        self.message = message
        self.status_code = status_code
        self.errors = errors or []
        self.headers = headers
        super().__init__(message)
