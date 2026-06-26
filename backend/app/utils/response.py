"""Helpers for building standardized API response payloads."""

from typing import Any


def success_response(
    data: Any = None,
    message: str = "",
) -> dict[str, Any]:
    """Return the standard success response envelope."""
    return {
        "success": True,
        "message": message,
        "data": data if data is not None else {},
    }


def error_response_payload(
    message: str,
    errors: list[Any] | None = None,
) -> dict[str, Any]:
    """Return the standard error response envelope."""
    return {
        "success": False,
        "message": message,
        "errors": errors or [],
    }
