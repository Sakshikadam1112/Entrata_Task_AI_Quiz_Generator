"""MongoDB index definitions."""

from typing import Any

from motor.motor_asyncio import AsyncIOMotorDatabase
from pymongo import ASCENDING, DESCENDING

from app.core.logging import app_logger


async def create_indexes(database: AsyncIOMotorDatabase[Any]) -> None:
    """Create all MongoDB indexes required by the application."""
    await database["users"].create_index(
        [("email", ASCENDING)],
        unique=True,
        name="uniq_users_email",
    )

    await database["quizzes"].create_index(
        [("created_by", ASCENDING)],
        name="idx_quizzes_created_by",
    )
    await database["quizzes"].create_index(
        [("topic", ASCENDING)],
        name="idx_quizzes_topic",
    )
    await database["quizzes"].create_index(
        [("created_at", DESCENDING)],
        name="idx_quizzes_created_at",
    )

    await database["quiz_attempts"].create_index(
        [("user_id", ASCENDING)],
        name="idx_quiz_attempts_user_id",
    )
    await database["quiz_attempts"].create_index(
        [("quiz_id", ASCENDING)],
        name="idx_quiz_attempts_quiz_id",
    )
    await database["quiz_attempts"].create_index(
        [("submitted_at", DESCENDING)],
        name="idx_quiz_attempts_submitted_at",
    )
    await database["quiz_attempts"].create_index(
        [("quiz_id", ASCENDING), ("user_id", ASCENDING), ("submitted_at", DESCENDING)],
        name="idx_quiz_attempts_quiz_user_submitted_at",
    )
    app_logger.info("MongoDB indexes ensured")
