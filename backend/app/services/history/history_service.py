"""Business service for quiz history and review workflows."""

from datetime import datetime
from math import ceil
from typing import Literal

from app.core.logging import app_logger
from app.exceptions.history_exceptions import (
    AttemptNotFoundException,
    UnauthorizedHistoryAccessException,
)
from app.exceptions.quiz_submission_exceptions import QuizNotFoundException
from app.repositories.quiz_attempt_repository import QuizAttemptRepository
from app.repositories.quiz_repository import QuizRepository
from app.schemas.history import (
    DeleteAttemptData,
    DeleteAttemptResponse,
    HistoryAttemptDetailsData,
    HistoryAttemptDetailsResponse,
    HistoryData,
    HistoryItem,
    HistoryResponse,
    Pagination,
)
from app.services.quiz.feedback_service import FeedbackService

HistorySortField = Literal["submitted_at", "score"]
SortOrder = Literal["asc", "desc"]


class HistoryService:
    """Coordinate quiz history listing, review, and deletion."""

    def __init__(
        self,
        attempt_repository: QuizAttemptRepository,
        quiz_repository: QuizRepository,
        feedback_service: FeedbackService | None = None,
    ) -> None:
        self._attempt_repository = attempt_repository
        self._quiz_repository = quiz_repository
        self._feedback_service = feedback_service or FeedbackService()

    async def get_history(
        self,
        user_id: str,
        page: int = 1,
        limit: int = 10,
        topic: str | None = None,
        sort_by: HistorySortField = "submitted_at",
        order: SortOrder = "desc",
        start_date: datetime | None = None,
        end_date: datetime | None = None,
    ) -> HistoryResponse:
        """Return a paginated history list for the user."""
        app_logger.info("Fetching quiz history for user '%s'", user_id)
        skip = (page - 1) * limit
        attempts = await self._attempt_repository.get_user_attempts_paginated(
            user_id=user_id,
            skip=skip,
            limit=limit,
            topic=topic,
            sort_by=sort_by,
            order=order,
            start_date=start_date,
            end_date=end_date,
        )
        total = await self._attempt_repository.count_user_attempts(
            user_id=user_id,
            topic=topic,
            start_date=start_date,
            end_date=end_date,
        )

        items = [
            HistoryItem(
                attempt_id=str(attempt["_id"]),
                quiz_id=str(attempt["quiz_id"]),
                topic=attempt["topic"],
                score=attempt["score"],
                total_questions=attempt["total_questions"],
                percentage=self._calculate_percentage(
                    attempt["score"],
                    attempt["total_questions"],
                ),
                submitted_at=attempt["submitted_at"],
            )
            for attempt in attempts
        ]

        return HistoryResponse(
            data=HistoryData(
                items=items,
                pagination=Pagination(
                    page=page,
                    limit=limit,
                    total=total,
                    pages=ceil(total / limit) if total else 0,
                ),
            ),
        )

    async def get_attempt_details(
        self,
        attempt_id: str,
        user_id: str,
    ) -> HistoryAttemptDetailsResponse:
        """Return detailed feedback for a previous attempt."""
        attempt = await self._get_owned_attempt(attempt_id, user_id)
        quiz = await self._quiz_repository.get_quiz_by_id(str(attempt["quiz_id"]))
        if quiz is None:
            raise QuizNotFoundException()

        feedback = self._feedback_service.generate_feedback(quiz, attempt["answers"])
        return HistoryAttemptDetailsResponse(
            data=HistoryAttemptDetailsData(
                attempt_id=str(attempt["_id"]),
                quiz_id=str(attempt["quiz_id"]),
                topic=quiz["topic"],
                score=attempt["score"],
                total_questions=attempt["total_questions"],
                percentage=self._calculate_percentage(
                    attempt["score"],
                    attempt["total_questions"],
                ),
                submitted_at=attempt["submitted_at"],
                feedback=feedback,
            ),
        )

    async def delete_attempt(self, attempt_id: str, user_id: str) -> DeleteAttemptResponse:
        """Delete one of the user's attempts."""
        attempt = await self._get_owned_attempt(attempt_id, user_id)
        deleted = await self._attempt_repository.delete_attempt(attempt_id)
        app_logger.info("Deleted attempt '%s' for user '%s'", attempt_id, user_id)
        return DeleteAttemptResponse(
            data=DeleteAttemptData(attempt_id=str(attempt["_id"]), deleted=deleted),
        )

    async def _get_owned_attempt(self, attempt_id: str, user_id: str) -> dict:
        """Fetch an attempt and ensure it belongs to the current user."""
        attempt = await self._attempt_repository.get_attempt_by_id(attempt_id)
        if attempt is None:
            raise AttemptNotFoundException()
        if str(attempt["user_id"]) != user_id:
            app_logger.warning(
                "Unauthorized history access for user '%s' and attempt '%s'",
                user_id,
                attempt_id,
            )
            raise UnauthorizedHistoryAccessException()
        return attempt

    @staticmethod
    def _calculate_percentage(score: int, total_questions: int) -> float:
        """Return a rounded score percentage."""
        return round((score / total_questions) * 100, 2)
