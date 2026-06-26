"""Tests for quiz history and statistics services."""

from datetime import UTC, datetime

import pytest
from bson import ObjectId

from app.exceptions.history_exceptions import UnauthorizedHistoryAccessException
from app.services.history.history_service import HistoryService
from app.services.history.statistics_service import StatisticsService


USER_ID = "65d4f7d8f4c0a4f8c0a1b2c3"
OTHER_USER_ID = "65d4f7d8f4c0a4f8c0a1b2c4"
QUIZ_ID = "6871ab23f4c0a4f8c0a1b2c3"
ATTEMPT_ID = "6871ad43f4c0a4f8c0a1b2d4"
SUBMITTED_AT = datetime(2026, 6, 27, tzinfo=UTC)


def make_quiz() -> dict:
    """Return a persisted quiz-like document."""
    return {
        "_id": ObjectId(QUIZ_ID),
        "topic": "Neural Networks",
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


def make_attempt(user_id: str = USER_ID) -> dict:
    """Return a persisted attempt-like document."""
    return {
        "_id": ObjectId(ATTEMPT_ID),
        "quiz_id": ObjectId(QUIZ_ID),
        "user_id": ObjectId(user_id),
        "topic": "Neural Networks",
        "score": 4,
        "total_questions": 5,
        "answers": [
            {"question_id": f"q{i}", "selected_answer": "A", "is_correct": True}
            for i in range(1, 6)
        ],
        "submitted_at": SUBMITTED_AT,
    }


class FakeAttemptRepository:
    """In-memory attempt repository for history service tests."""

    def __init__(self, attempt: dict | None = None) -> None:
        self.attempt = attempt or make_attempt()
        self.deleted = False

    async def get_user_attempts_paginated(self, **_: object) -> list[dict]:
        """Return one attempt for history listing."""
        return [self.attempt]

    async def count_user_attempts(self, **_: object) -> int:
        """Return the configured count."""
        return 1

    async def get_attempt_by_id(self, attempt_id: str) -> dict | None:
        """Return the configured attempt when the id matches."""
        if attempt_id != str(self.attempt["_id"]):
            return None
        return self.attempt

    async def delete_attempt(self, attempt_id: str) -> bool:
        """Mark the attempt deleted when the id matches."""
        self.deleted = attempt_id == str(self.attempt["_id"])
        return self.deleted

    async def get_user_statistics(self, _: str) -> dict:
        """Return aggregate statistics."""
        return {
            "total_attempts": 2,
            "average_score": 3.5,
            "highest_score": 5,
            "lowest_score": 2,
            "total_questions_answered": 10,
            "accuracy_percentage": 70,
        }


class FakeQuizRepository:
    """In-memory quiz repository for history service tests."""

    async def get_quiz_by_id(self, quiz_id: str) -> dict | None:
        """Return a quiz when the id matches."""
        if quiz_id != QUIZ_ID:
            return None
        return make_quiz()


@pytest.mark.asyncio
async def test_get_history_returns_paginated_items() -> None:
    """History listing maps attempts into response items."""
    service = HistoryService(
        attempt_repository=FakeAttemptRepository(),
        quiz_repository=FakeQuizRepository(),
    )

    response = await service.get_history(user_id=USER_ID, page=1, limit=10)

    assert response.data.items[0].topic == "Neural Networks"
    assert response.data.items[0].percentage == 80
    assert response.data.pagination.total == 1
    assert response.data.pagination.pages == 1


@pytest.mark.asyncio
async def test_get_attempt_details_returns_feedback() -> None:
    """Attempt review includes feedback from the stored quiz."""
    service = HistoryService(
        attempt_repository=FakeAttemptRepository(),
        quiz_repository=FakeQuizRepository(),
    )

    response = await service.get_attempt_details(attempt_id=ATTEMPT_ID, user_id=USER_ID)

    assert response.data.topic == "Neural Networks"
    assert response.data.feedback[0].question == "Question 1?"
    assert response.data.feedback[0].explanation == "Explanation 1"


@pytest.mark.asyncio
async def test_get_attempt_details_rejects_other_users_attempt() -> None:
    """Users cannot review another user's attempt."""
    service = HistoryService(
        attempt_repository=FakeAttemptRepository(make_attempt(OTHER_USER_ID)),
        quiz_repository=FakeQuizRepository(),
    )

    with pytest.raises(UnauthorizedHistoryAccessException):
        await service.get_attempt_details(attempt_id=ATTEMPT_ID, user_id=USER_ID)


@pytest.mark.asyncio
async def test_delete_attempt_deletes_owned_attempt() -> None:
    """Owned attempts can be deleted."""
    attempt_repository = FakeAttemptRepository()
    service = HistoryService(
        attempt_repository=attempt_repository,
        quiz_repository=FakeQuizRepository(),
    )

    response = await service.delete_attempt(attempt_id=ATTEMPT_ID, user_id=USER_ID)

    assert response.data.deleted is True
    assert attempt_repository.deleted is True


@pytest.mark.asyncio
async def test_statistics_service_returns_rounded_stats() -> None:
    """Statistics service maps repository aggregation output."""
    service = StatisticsService(attempt_repository=FakeAttemptRepository())

    response = await service.get_user_statistics(user_id=USER_ID)

    assert response.data.total_attempts == 2
    assert response.data.average_score == 3.5
    assert response.data.accuracy_percentage == 70
