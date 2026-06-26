"""FastAPI application entrypoint."""

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.core.config import settings
from app.core.logging import app_logger, configure_logging
from app.db.database import close_mongo_connection, connect_to_mongo
from app.exceptions.handlers import register_exception_handlers
from app.middleware.cors_middleware import configure_cors
from app.middleware.request_logging_middleware import request_logging_middleware
from app.routers import auth, health_router, history, quiz, quiz_submission


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncIterator[None]:
    """Run application startup and shutdown tasks."""
    configure_logging()
    app_logger.info("Starting %s %s", settings.app_name, settings.app_version)
    await connect_to_mongo()
    yield
    await close_mongo_connection()
    app_logger.info("Application shutdown complete")


def create_app() -> FastAPI:
    """Create and configure the FastAPI application."""
    app = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        lifespan=lifespan,
        docs_url="/docs",
        redoc_url="/redoc",
        openapi_url=f"{settings.api_prefix}/openapi.json",
    )

    configure_cors(app)
    register_exception_handlers(app)

    app.middleware("http")(request_logging_middleware)
    app.include_router(health_router.router)
    app.include_router(auth.router, prefix=settings.api_prefix)
    app.include_router(quiz.router, prefix=settings.api_prefix)
    app.include_router(quiz_submission.router, prefix=settings.api_prefix)
    app.include_router(history.router, prefix=settings.api_prefix)

    return app


app = create_app()
