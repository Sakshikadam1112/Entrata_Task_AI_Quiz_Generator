"""Business service for quiz submission and attempt review."""

from typing import Any

from app.core.logging import app_logger, error_logger
from app.exceptions.quiz_submission_exceptions import (
    QuizAttemptNotFoundException,
    QuizNotFoundException,
    UnauthorizedQuizAccessException,
)
from app.repositories.quiz_attempt_repository import QuizAttemptRepository
from app.repositories.quiz_repository import QuizRepository
from app.schemas.quiz_submission import (
    QuizAttemptReviewData,
    QuizAttemptReviewResponse,
    QuizSubmitData,
    QuizSubmitRequest,
    QuizSubmitResponse,
)
from app.services.quiz.feedback_service import FeedbackService
from app.services.quiz.scoring_service import ScoringService


class QuizSubmissionService:
    """Coordinate quiz submission, scoring, feedback, and attempt review."""

    def __init__(
        self,
        quiz_repository: QuizRepository,
        attempt_repository: QuizAttemptRepository,
        scoring_service: ScoringService | None = None,
        feedback_service: FeedbackService | None = None,
    ) -> None:
        self._quiz_repository = quiz_repository
        self._attempt_repository = attempt_repository
        self._scoring_service = scoring_service or ScoringService()
        self._feedback_service = feedback_service or FeedbackService()

    async def submit_quiz(
        self,
        payload: QuizSubmitRequest,
        user_id: str,
    ) -> QuizSubmitResponse:
        """Submit answers for a quiz and persist the resulting attempt."""
        app_logger.info("Submitting quiz '%s' for user '%s'", payload.quiz_id, user_id)
        try:
            quiz = await self._get_user_quiz(payload.quiz_id, user_id)
            score, attempt_answers = self._scoring_service.calculate_score(
                quiz=quiz,
                user_answers=payload.answers,
            )

            attempt = await self._attempt_repository.create_attempt(
                quiz_id=payload.quiz_id,
                user_id=user_id,
                score=score,
                total_questions=len(quiz["questions"]),
                answers=attempt_answers,
            )
            app_logger.info(
                "Quiz attempt '%s' created for user '%s', quiz '%s', score '%s'",
                str(attempt["_id"]),
                user_id,
                payload.quiz_id,
                score,
            )

            answer_documents = [answer.model_dump() for answer in attempt_answers]
            feedback = self._feedback_service.generate_feedback(quiz, answer_documents)
            total_questions = len(quiz["questions"])
            return QuizSubmitResponse(
                data=QuizSubmitData(
                    attempt_id=str(attempt["_id"]),
                    score=score,
                    total_questions=total_questions,
                    percentage=self._calculate_percentage(score, total_questions),
                    feedback=feedback,
                ),
            )
        except Exception:
            error_logger.exception(
                "Quiz submission failed for user '%s' and quiz '%s'",
                user_id,
                payload.quiz_id,
            )
            raise

    async def get_attempt_details(
        self,
        attempt_id: str,
        user_id: str,
    ) -> QuizAttemptReviewResponse:
        """Return detailed review data for one of the user's attempts."""
        attempt = await self._attempt_repository.get_attempt_by_id(attempt_id)
        if attempt is None:
            raise QuizAttemptNotFoundException()
        if str(attempt["user_id"]) != user_id:
            raise UnauthorizedQuizAccessException("You can only access your own attempts")

        quiz = await self._quiz_repository.get_quiz_by_id(str(attempt["quiz_id"]))
        if quiz is None:
            raise QuizNotFoundException()

        feedback = self._feedback_service.generate_feedback(quiz, attempt["answers"])
        return QuizAttemptReviewResponse(
            data=QuizAttemptReviewData(
                attempt_id=str(attempt["_id"]),
                quiz_id=str(attempt["quiz_id"]),
                topic=quiz["topic"],
                score=attempt["score"],
                total_questions=attempt["total_questions"],
                percentage=self._calculate_percentage(
                    attempt["score"],
                    attempt["total_questions"],
                ),
                feedback=feedback,
            ),
        )

    async def _get_user_quiz(self, quiz_id: str, user_id: str) -> dict[str, Any]:
        """Fetch a quiz and ensure it belongs to the current user."""
        quiz = await self._quiz_repository.get_quiz_by_id(quiz_id)
        if quiz is None:
            raise QuizNotFoundException()
        if str(quiz["created_by"]) != user_id:
            raise UnauthorizedQuizAccessException("You can only submit your own quizzes")
        return quiz

    @staticmethod
    def _calculate_percentage(score: int, total_questions: int) -> float:
        """Return a rounded score percentage."""
        return round((score / total_questions) * 100, 2)
