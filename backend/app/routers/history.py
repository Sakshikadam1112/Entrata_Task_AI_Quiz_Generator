"""Quiz history, review, and statistics routes."""

from datetime import datetime
from typing import Annotated, Any, Literal

from fastapi import APIRouter, Depends, Query, status
from motor.motor_asyncio import AsyncIOMotorDatabase

from app.dependencies.auth import get_current_active_user
from app.dependencies.db_dependency import get_db
from app.repositories.quiz_attempt_repository import QuizAttemptRepository
from app.repositories.quiz_repository import QuizRepository
from app.schemas.history import (
    DeleteAttemptResponse,
    HistoryAttemptDetailsResponse,
    HistoryResponse,
)
from app.schemas.statistics import UserStatisticsResponse
from app.schemas.user import UserResponse
from app.services.history.history_service import HistoryService
from app.services.history.statistics_service import StatisticsService


router = APIRouter(prefix="/history", tags=["History"])


def get_history_service(
    database: Annotated[AsyncIOMotorDatabase[Any], Depends(get_db)],
) -> HistoryService:
    """Create the history service from request dependencies."""
    return HistoryService(
        attempt_repository=QuizAttemptRepository(database),
        quiz_repository=QuizRepository(database),
    )


def get_statistics_service(
    database: Annotated[AsyncIOMotorDatabase[Any], Depends(get_db)],
) -> StatisticsService:
    """Create the statistics service from request dependencies."""
    return StatisticsService(attempt_repository=QuizAttemptRepository(database))


@router.get(
    "",
    response_model=HistoryResponse,
    status_code=status.HTTP_200_OK,
    summary="Get quiz history",
)
async def get_history(
    current_user: Annotated[UserResponse, Depends(get_current_active_user)],
    history_service: Annotated[HistoryService, Depends(get_history_service)],
    page: Annotated[int, Query(ge=1, examples=[1])] = 1,
    limit: Annotated[int, Query(ge=1, le=100, examples=[10])] = 10,
    topic: Annotated[str | None, Query(examples=["Neural Networks"])] = None,
    sort_by: Annotated[
        Literal["submitted_at", "score"],
        Query(examples=["submitted_at"]),
    ] = "submitted_at",
    order: Annotated[Literal["asc", "desc"], Query(examples=["desc"])] = "desc",
    start_date: Annotated[
        datetime | None,
        Query(description="Filter attempts submitted at or after this datetime."),
    ] = None,
    end_date: Annotated[
        datetime | None,
        Query(description="Filter attempts submitted at or before this datetime."),
    ] = None,
) -> HistoryResponse:
    """Return paginated quiz attempts for the authenticated user."""
    return await history_service.get_history(
        user_id=current_user.id,
        page=page,
        limit=limit,
        topic=topic,
        sort_by=sort_by,
        order=order,
        start_date=start_date,
        end_date=end_date,
    )


@router.get(
    "/attempt/{attempt_id}",
    response_model=HistoryAttemptDetailsResponse,
    status_code=status.HTTP_200_OK,
    summary="Get quiz attempt review",
)
async def get_attempt_details(
    attempt_id: str,
    current_user: Annotated[UserResponse, Depends(get_current_active_user)],
    history_service: Annotated[HistoryService, Depends(get_history_service)],
) -> HistoryAttemptDetailsResponse:
    """Return detailed review feedback for an authenticated user's attempt."""
    return await history_service.get_attempt_details(
        attempt_id=attempt_id,
        user_id=current_user.id,
    )


@router.get(
    "/stats",
    response_model=UserStatisticsResponse,
    status_code=status.HTTP_200_OK,
    summary="Get quiz statistics",
)
async def get_user_statistics(
    current_user: Annotated[UserResponse, Depends(get_current_active_user)],
    statistics_service: Annotated[StatisticsService, Depends(get_statistics_service)],
) -> UserStatisticsResponse:
    """Return aggregate quiz statistics for the authenticated user."""
    return await statistics_service.get_user_statistics(user_id=current_user.id)


@router.delete(
    "/attempt/{attempt_id}",
    response_model=DeleteAttemptResponse,
    status_code=status.HTTP_200_OK,
    summary="Delete quiz attempt",
)
async def delete_attempt(
    attempt_id: str,
    current_user: Annotated[UserResponse, Depends(get_current_active_user)],
    history_service: Annotated[HistoryService, Depends(get_history_service)],
) -> DeleteAttemptResponse:
    """Delete one attempt owned by the authenticated user."""
    return await history_service.delete_attempt(attempt_id=attempt_id, user_id=current_user.id)
