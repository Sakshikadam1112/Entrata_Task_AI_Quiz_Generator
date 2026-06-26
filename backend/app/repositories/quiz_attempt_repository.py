"""Quiz attempt repository containing MongoDB operations only."""

from datetime import UTC, datetime
from typing import Any, Literal

from motor.motor_asyncio import AsyncIOMotorDatabase
from pymongo import ASCENDING, DESCENDING

from app.models.quiz_attempt import AttemptAnswer
from app.repositories.base_repository import BaseRepository

SortDirection = Literal[1, -1]


class QuizAttemptRepository(BaseRepository):
    """Data access layer for the quiz_attempts collection."""

    def __init__(self, database: AsyncIOMotorDatabase[Any]) -> None:
        self._collection = database["quiz_attempts"]

    async def create_attempt(
        self,
        quiz_id: str,
        user_id: str,
        score: int,
        total_questions: int,
        answers: list[AttemptAnswer] | list[dict[str, Any]],
    ) -> dict[str, Any]:
        """Create a quiz attempt document."""
        quiz_object_id = self._to_object_id(quiz_id)
        user_object_id = self._to_object_id(user_id)
        if quiz_object_id is None:
            raise ValueError("Invalid quiz_id ObjectId")
        if user_object_id is None:
            raise ValueError("Invalid user_id ObjectId")

        answer_documents = [
            answer.model_dump() if isinstance(answer, AttemptAnswer) else answer
            for answer in answers
        ]
        attempt_document = {
            "quiz_id": quiz_object_id,
            "user_id": user_object_id,
            "score": score,
            "total_questions": total_questions,
            "answers": answer_documents,
            "submitted_at": datetime.now(UTC),
        }

        result = await self._collection.insert_one(attempt_document)
        attempt = await self._collection.find_one({"_id": result.inserted_id})
        if attempt is None:
            raise RuntimeError("Failed to create quiz attempt")
        return attempt

    async def get_attempt_by_id(self, attempt_id: str) -> dict[str, Any] | None:
        """Return a quiz attempt by id."""
        object_id = self._to_object_id(attempt_id)
        if object_id is None:
            return None
        return await self._collection.find_one({"_id": object_id})

    async def get_attempts_by_user(
        self,
        user_id: str,
        skip: int = 0,
        limit: int = 20,
        sort: tuple[str, SortDirection] = ("submitted_at", DESCENDING),
    ) -> list[dict[str, Any]]:
        """Return paginated quiz attempts for a user."""
        object_id = self._to_object_id(user_id)
        if object_id is None:
            return []

        cursor = (
            self._collection.find({"user_id": object_id})
            .sort(sort[0], sort[1])
            .skip(skip)
            .limit(limit)
        )
        return [document async for document in cursor]

    async def get_attempts_by_quiz(
        self,
        quiz_id: str,
        skip: int = 0,
        limit: int = 20,
        sort: tuple[str, SortDirection] = ("submitted_at", DESCENDING),
    ) -> list[dict[str, Any]]:
        """Return paginated attempts for a quiz."""
        object_id = self._to_object_id(quiz_id)
        if object_id is None:
            return []

        cursor = (
            self._collection.find({"quiz_id": object_id})
            .sort(sort[0], sort[1])
            .skip(skip)
            .limit(limit)
        )
        return [document async for document in cursor]

    async def get_latest_attempt(self, quiz_id: str, user_id: str) -> dict[str, Any] | None:
        """Return the latest attempt for a quiz by a user."""
        quiz_object_id = self._to_object_id(quiz_id)
        user_object_id = self._to_object_id(user_id)
        if quiz_object_id is None or user_object_id is None:
            return None

        return await self._collection.find_one(
            {"quiz_id": quiz_object_id, "user_id": user_object_id},
            sort=[("submitted_at", DESCENDING)],
        )

    async def get_user_attempts_paginated(
        self,
        user_id: str,
        skip: int,
        limit: int,
        topic: str | None = None,
        sort_by: str = "submitted_at",
        order: str = "desc",
        start_date: datetime | None = None,
        end_date: datetime | None = None,
    ) -> list[dict[str, Any]]:
        """Return paginated user attempts with quiz topic details."""
        user_object_id = self._to_object_id(user_id)
        if user_object_id is None:
            return []

        pipeline = self._history_pipeline(
            user_object_id=user_object_id,
            topic=topic,
            start_date=start_date,
            end_date=end_date,
        )
        sort_direction = ASCENDING if order == "asc" else DESCENDING
        pipeline.extend(
            [
                {"$sort": {sort_by: sort_direction}},
                {"$skip": skip},
                {"$limit": limit},
            ],
        )

        cursor = self._collection.aggregate(pipeline)
        return [document async for document in cursor]

    async def count_user_attempts(
        self,
        user_id: str,
        topic: str | None = None,
        start_date: datetime | None = None,
        end_date: datetime | None = None,
    ) -> int:
        """Count user attempts after history filters are applied."""
        user_object_id = self._to_object_id(user_id)
        if user_object_id is None:
            return 0

        pipeline = self._history_pipeline(
            user_object_id=user_object_id,
            topic=topic,
            start_date=start_date,
            end_date=end_date,
        )
        pipeline.append({"$count": "total"})
        result = [document async for document in self._collection.aggregate(pipeline)]
        return result[0]["total"] if result else 0

    async def delete_attempt(self, attempt_id: str) -> bool:
        """Delete an attempt by id."""
        object_id = self._to_object_id(attempt_id)
        if object_id is None:
            return False
        result = await self._collection.delete_one({"_id": object_id})
        return result.deleted_count == 1

    async def get_user_statistics(self, user_id: str) -> dict[str, Any]:
        """Return aggregate statistics for a user's attempts."""
        user_object_id = self._to_object_id(user_id)
        if user_object_id is None:
            return self._empty_statistics()

        pipeline: list[dict[str, Any]] = [
            {"$match": {"user_id": user_object_id}},
            {
                "$group": {
                    "_id": None,
                    "total_attempts": {"$sum": 1},
                    "total_score": {"$sum": "$score"},
                    "highest_score": {"$max": "$score"},
                    "lowest_score": {"$min": "$score"},
                    "total_questions_answered": {"$sum": "$total_questions"},
                },
            },
            {
                "$project": {
                    "_id": 0,
                    "total_attempts": 1,
                    "average_score": {
                        "$cond": [
                            {"$eq": ["$total_attempts", 0]},
                            0,
                            {"$divide": ["$total_score", "$total_attempts"]},
                        ],
                    },
                    "highest_score": {"$ifNull": ["$highest_score", 0]},
                    "lowest_score": {"$ifNull": ["$lowest_score", 0]},
                    "total_questions_answered": 1,
                    "accuracy_percentage": {
                        "$cond": [
                            {"$eq": ["$total_questions_answered", 0]},
                            0,
                            {
                                "$multiply": [
                                    {
                                        "$divide": [
                                            "$total_score",
                                            "$total_questions_answered",
                                        ],
                                    },
                                    100,
                                ],
                            },
                        ],
                    },
                },
            },
        ]

        result = [document async for document in self._collection.aggregate(pipeline)]
        return result[0] if result else self._empty_statistics()

    def _history_pipeline(
        self,
        user_object_id: Any,
        topic: str | None = None,
        start_date: datetime | None = None,
        end_date: datetime | None = None,
    ) -> list[dict[str, Any]]:
        """Build the shared quiz-history aggregation pipeline."""
        match: dict[str, Any] = {"user_id": user_object_id}
        submitted_at_filter: dict[str, datetime] = {}
        if start_date is not None:
            submitted_at_filter["$gte"] = start_date
        if end_date is not None:
            submitted_at_filter["$lte"] = end_date
        if submitted_at_filter:
            match["submitted_at"] = submitted_at_filter

        pipeline: list[dict[str, Any]] = [
            {"$match": match},
            {
                "$lookup": {
                    "from": "quizzes",
                    "localField": "quiz_id",
                    "foreignField": "_id",
                    "as": "quiz",
                },
            },
            {"$unwind": "$quiz"},
        ]

        if topic:
            pipeline.append(
                {
                    "$match": {
                        "quiz.topic": {
                            "$regex": topic.strip(),
                            "$options": "i",
                        },
                    },
                },
            )

        pipeline.append({"$addFields": {"topic": "$quiz.topic"}})
        pipeline.append({"$project": {"quiz": 0}})
        return pipeline

    @staticmethod
    def _empty_statistics() -> dict[str, Any]:
        """Return the zero-state statistics payload."""
        return {
            "total_attempts": 0,
            "average_score": 0,
            "highest_score": 0,
            "lowest_score": 0,
            "total_questions_answered": 0,
            "accuracy_percentage": 0,
        }
