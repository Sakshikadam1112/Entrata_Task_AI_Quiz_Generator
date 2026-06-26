"""Quiz repository containing MongoDB operations only."""

from datetime import UTC, datetime
from typing import Any, Literal

from motor.motor_asyncio import AsyncIOMotorDatabase
from pymongo import ASCENDING, DESCENDING

from app.models.quiz import Question
from app.repositories.base_repository import BaseRepository

SortDirection = Literal[1, -1]


class QuizRepository(BaseRepository):
    """Data access layer for the quizzes collection."""

    def __init__(self, database: AsyncIOMotorDatabase[Any]) -> None:
        self._collection = database["quizzes"]

    async def create_quiz(
        self,
        topic: str,
        questions: list[Question] | list[dict[str, Any]],
        created_by: str,
    ) -> dict[str, Any]:
        """Create a quiz document."""
        created_by_id = self._to_object_id(created_by)
        if created_by_id is None:
            raise ValueError("Invalid created_by ObjectId")

        now = datetime.now(UTC)
        question_documents = [
            question.model_dump() if isinstance(question, Question) else question
            for question in questions
        ]
        quiz_document = {
            "topic": topic,
            "questions": question_documents,
            "created_by": created_by_id,
            "created_at": now,
            "updated_at": now,
        }

        result = await self._collection.insert_one(quiz_document)
        quiz = await self._collection.find_one({"_id": result.inserted_id})
        if quiz is None:
            raise RuntimeError("Failed to create quiz")
        return quiz

    async def get_quiz_by_id(self, quiz_id: str) -> dict[str, Any] | None:
        """Return a quiz by id."""
        object_id = self._to_object_id(quiz_id)
        if object_id is None:
            return None
        return await self._collection.find_one({"_id": object_id})

    async def get_quizzes_by_user(
        self,
        user_id: str,
        skip: int = 0,
        limit: int = 20,
        sort: tuple[str, SortDirection] = ("created_at", DESCENDING),
    ) -> list[dict[str, Any]]:
        """Return paginated quizzes created by a user."""
        object_id = self._to_object_id(user_id)
        if object_id is None:
            return []

        cursor = (
            self._collection.find({"created_by": object_id})
            .sort(sort[0], sort[1])
            .skip(skip)
            .limit(limit)
        )
        return [document async for document in cursor]

    async def update_quiz(
        self,
        quiz_id: str,
        update_data: dict[str, Any],
    ) -> dict[str, Any] | None:
        """Update a quiz and return the updated document."""
        object_id = self._to_object_id(quiz_id)
        if object_id is None:
            return None

        update_data = dict(update_data)
        update_data["updated_at"] = datetime.now(UTC)

        await self._collection.update_one(
            {"_id": object_id},
            {"$set": update_data},
        )
        return await self.get_quiz_by_id(quiz_id)

    async def delete_quiz(self, quiz_id: str) -> bool:
        """Delete a quiz by id."""
        object_id = self._to_object_id(quiz_id)
        if object_id is None:
            return False

        result = await self._collection.delete_one({"_id": object_id})
        return result.deleted_count == 1


__all__ = ["ASCENDING", "DESCENDING", "QuizRepository"]
