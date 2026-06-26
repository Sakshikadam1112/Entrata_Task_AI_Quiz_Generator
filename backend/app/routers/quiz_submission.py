"""Quiz submission and review routes."""

from typing import Annotated, Any

from fastapi import APIRouter, Depends, status
from motor.motor_asyncio import AsyncIOMotorDatabase

from app.dependencies.auth import get_current_active_user
from app.dependencies.db_dependency import get_db
from app.repositories.quiz_attempt_repository import QuizAttemptRepository
from app.repositories.quiz_repository import QuizRepository
from app.schemas.quiz_submission import (
    QuizAttemptReviewResponse,
    QuizSubmitRequest,
    QuizSubmitResponse,
)
from app.schemas.user import UserResponse
from app.services.quiz.quiz_submission_service import QuizSubmissionService


router = APIRouter(prefix="/quiz", tags=["Quiz Submission"])


def get_quiz_submission_service(
    database: Annotated[AsyncIOMotorDatabase[Any], Depends(get_db)],
) -> QuizSubmissionService:
    """Create the quiz submission service from request dependencies."""
    return QuizSubmissionService(
        quiz_repository=QuizRepository(database),
        attempt_repository=QuizAttemptRepository(database),
    )


@router.post(
    "/submit",
    response_model=QuizSubmitResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Submit quiz answers",
)
async def submit_quiz(
    payload: QuizSubmitRequest,
    current_user: Annotated[UserResponse, Depends(get_current_active_user)],
    quiz_submission_service: Annotated[
        QuizSubmissionService,
        Depends(get_quiz_submission_service),
    ],
) -> QuizSubmitResponse:
    """Submit answers for an authenticated user's quiz."""
    return await quiz_submission_service.submit_quiz(payload=payload, user_id=current_user.id)


@router.get(
    "/attempt/{attempt_id}",
    response_model=QuizAttemptReviewResponse,
    status_code=status.HTTP_200_OK,
    summary="Get quiz attempt details",
)
async def get_attempt_details(
    attempt_id: str,
    current_user: Annotated[UserResponse, Depends(get_current_active_user)],
    quiz_submission_service: Annotated[
        QuizSubmissionService,
        Depends(get_quiz_submission_service),
    ],
) -> QuizAttemptReviewResponse:
    """Return a detailed review for one of the authenticated user's attempts."""
    return await quiz_submission_service.get_attempt_details(
        attempt_id=attempt_id,
        user_id=current_user.id,
    )
