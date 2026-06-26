"""Tests for quiz submission, scoring, and feedback services."""

from datetime import UTC, datetime

import pytest
from bson import ObjectId

from app.exceptions.quiz_submission_exceptions import (
    InvalidAnswerException,
    UnauthorizedQuizAccessException,
)
from app.schemas.quiz_submission import QuizSubmitRequest, SubmittedAnswer
from app.services.quiz.feedback_service import FeedbackService
from app.services.quiz.quiz_submission_service import QuizSubmissionService
from app.services.quiz.scoring_service import ScoringService


USER_ID = "65d4f7d8f4c0a4f8c0a1b2c3"
QUIZ_ID = "6871ab23f4c0a4f8c0a1b2c3"


def make_quiz() -> dict:
    """Return a persisted quiz-like document."""
    return {
        "_id": ObjectId(QUIZ_ID),
        "topic": "Neural Networks",
        "created_by": ObjectId(USER_ID),
        "questions": [
            {
                "question_id": f"q{i}",
                "question": f"Question {i}?",
                "options": ["A", "B", "C", "D"],
                "correct_answer": "A",
                "explanation": f"Explanation {i}",
            }
            for i in range(1, 6)
        ],
    }


class FakeQuizRepository:
    """In-memory quiz repository for service tests."""

    def __init__(self, quiz: dict | None) -> None:
        self.quiz = quiz

    async def get_quiz_by_id(self, quiz_id: str) -> dict | None:
        """Return the configured quiz when the id matches."""
        if self.quiz is None or quiz_id != str(self.quiz["_id"]):
            return None
        return self.quiz


class FakeAttemptRepository:
    """In-memory attempt repository for service tests."""

    def __init__(self) -> None:
        self.created_attempt: dict | None = None

    async def create_attempt(
        self,
        quiz_id: str,
        user_id: str,
        score: int,
        total_questions: int,
        answers: list,
    ) -> dict:
        """Persist an attempt in memory."""
        self.created_attempt = {
            "_id": ObjectId("6871ad43f4c0a4f8c0a1b2d4"),
            "quiz_id": ObjectId(quiz_id),
            "user_id": ObjectId(user_id),
            "score": score,
            "total_questions": total_questions,
            "answers": [
                answer.model_dump() if hasattr(answer, "model_dump") else answer
                for answer in answers
            ],
            "submitted_at": datetime.now(UTC),
        }
        return self.created_attempt

    async def get_attempt_by_id(self, attempt_id: str) -> dict | None:
        """Return the created attempt when the id matches."""
        if self.created_attempt is None or attempt_id != str(self.created_attempt["_id"]):
            return None
        return self.created_attempt


def make_answers(selected_answer: str = "A") -> list[SubmittedAnswer]:
    """Return one submitted answer for every quiz question."""
    return [
        SubmittedAnswer(question_id=f"q{i}", selected_answer=selected_answer)
        for i in range(1, 6)
    ]


def test_scoring_service_scores_and_builds_attempt_answers() -> None:
    """Scoring returns a score and persistence-ready answers."""
    score, attempt_answers = ScoringService().calculate_score(
        quiz=make_quiz(),
        user_answers=make_answers(),
    )

    assert score == 5
    assert len(attempt_answers) == 5
    assert all(answer.is_correct for answer in attempt_answers)


def test_scoring_service_rejects_mismatched_question_ids() -> None:
    """Scoring rejects answers that do not match the quiz questions."""
    answers = make_answers()
    answers[0] = SubmittedAnswer(question_id="not-in-quiz", selected_answer="A")

    with pytest.raises(InvalidAnswerException):
        ScoringService().calculate_score(quiz=make_quiz(), user_answers=answers)


def test_feedback_service_uses_quiz_explanations() -> None:
    """Feedback is built from the stored quiz document, not a model call."""
    quiz = make_quiz()
    feedback = FeedbackService().generate_feedback(
        quiz=quiz,
        attempt_answers=[
            {"question_id": "q1", "selected_answer": "B", "is_correct": False},
        ],
    )

    assert feedback[0].question == "Question 1?"
    assert feedback[0].correct_answer == "A"
    assert feedback[0].explanation == "Explanation 1"


@pytest.mark.asyncio
async def test_submit_quiz_persists_attempt_and_returns_feedback() -> None:
    """Submitting a quiz creates an attempt and returns the score summary."""
    quiz = make_quiz()
    attempt_repository = FakeAttemptRepository()
    service = QuizSubmissionService(
        quiz_repository=FakeQuizRepository(quiz),
        attempt_repository=attempt_repository,
    )
    payload = QuizSubmitRequest(quiz_id=QUIZ_ID, answers=make_answers("B"))

    response = await service.submit_quiz(payload=payload, user_id=USER_ID)

    assert response.data.score == 0
    assert response.data.total_questions == 5
    assert response.data.percentage == 0
    assert len(response.data.feedback) == 5
    assert attempt_repository.created_attempt is not None
    assert attempt_repository.created_attempt["score"] == 0


@pytest.mark.asyncio
async def test_get_attempt_details_rejects_other_users_attempt() -> None:
    """Attempt review is limited to the attempt owner."""
    quiz = make_quiz()
    attempt_repository = FakeAttemptRepository()
    await attempt_repository.create_attempt(
        quiz_id=QUIZ_ID,
        user_id=USER_ID,
        score=5,
        total_questions=5,
        answers=make_answers(),
    )
    service = QuizSubmissionService(
        quiz_repository=FakeQuizRepository(quiz),
        attempt_repository=attempt_repository,
    )

    with pytest.raises(UnauthorizedQuizAccessException):
        await service.get_attempt_details(
            attempt_id="6871ad43f4c0a4f8c0a1b2d4",
            user_id="65d4f7d8f4c0a4f8c0a1b2c4",
        )
