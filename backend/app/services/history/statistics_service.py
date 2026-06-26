"""Calculate user quiz history statistics."""

from app.core.logging import app_logger, error_logger
from app.exceptions.history_exceptions import StatisticsException
from app.repositories.quiz_attempt_repository import QuizAttemptRepository
from app.schemas.statistics import UserStatisticsData, UserStatisticsResponse


class StatisticsService:
    """Provide aggregate statistics for user quiz attempts."""

    def __init__(self, attempt_repository: QuizAttemptRepository) -> None:
        self._attempt_repository = attempt_repository

    async def get_user_statistics(self, user_id: str) -> UserStatisticsResponse:
        """Return aggregate quiz attempt statistics for the user."""
        app_logger.info("Fetching quiz statistics for user '%s'", user_id)
        try:
            stats = await self._attempt_repository.get_user_statistics(user_id)
            data = UserStatisticsData(
                total_attempts=stats["total_attempts"],
                average_score=round(stats["average_score"], 2),
                highest_score=stats["highest_score"],
                lowest_score=stats["lowest_score"],
                total_questions_answered=stats["total_questions_answered"],
                accuracy_percentage=round(stats["accuracy_percentage"], 2),
            )
            return UserStatisticsResponse(data=data)
        except Exception as exc:
            error_logger.exception("Statistics calculation failed for user '%s'", user_id)
            raise StatisticsException() from exc
