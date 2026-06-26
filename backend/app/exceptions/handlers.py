"""Exception handlers registered with FastAPI."""

from typing import Any

from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.core.constants import DEFAULT_ERROR_MESSAGE, VALIDATION_ERROR_MESSAGE
from app.core.logging import error_logger
from app.exceptions.base_exception import APIException
from app.utils.response import error_response_payload


def error_response(
    message: str,
    status_code: int,
    errors: list[Any] | None = None,
    headers: dict[str, str] | None = None,
) -> JSONResponse:
    """Build a standardized JSON error response."""
    return JSONResponse(
        status_code=status_code,
        headers=headers,
        content=error_response_payload(message=message, errors=errors),
    )


async def api_exception_handler(_: Request, exc: APIException) -> JSONResponse:
    """Handle application-level exceptions."""
    return error_response(
        message=exc.message,
        status_code=exc.status_code,
        errors=exc.errors,
        headers=exc.headers,
    )


async def validation_exception_handler(
    _: Request,
    exc: RequestValidationError,
) -> JSONResponse:
    """Handle FastAPI request validation errors."""
    return error_response(
        message=VALIDATION_ERROR_MESSAGE,
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        errors=exc.errors(),
    )


async def global_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    """Handle unexpected exceptions without leaking internals."""
    error_logger.exception(
        "Unhandled exception for %s %s",
        request.method,
        request.url.path,
        exc_info=exc,
    )
    return error_response(
        message=DEFAULT_ERROR_MESSAGE,
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
    )


def register_exception_handlers(app: FastAPI) -> None:
    """Register all global exception handlers."""
    app.add_exception_handler(APIException, api_exception_handler)
    app.add_exception_handler(RequestValidationError, validation_exception_handler)
    app.add_exception_handler(Exception, global_exception_handler)
