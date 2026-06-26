"""User repository containing MongoDB operations only."""

from datetime import UTC, datetime
from typing import Any

from bson import ObjectId
from motor.motor_asyncio import AsyncIOMotorDatabase
from pymongo.errors import DuplicateKeyError

from app.exceptions.base_exception import APIException


class UserRepository:
    """Data access layer for the users collection."""

    def __init__(self, database: AsyncIOMotorDatabase[Any]) -> None:
        self._collection = database["users"]

    async def create_user(self, name: str, email: str, hashed_password: str) -> dict[str, Any]:
        """Create a user document and return the stored user."""
        now = datetime.now(UTC)
        user_document = {
            "name": name,
            "email": email.lower(),
            "password": hashed_password,
            "created_at": now,
            "updated_at": now,
        }

        try:
            result = await self._collection.insert_one(user_document)
        except DuplicateKeyError as exc:
            raise APIException("Email already registered", status_code=409) from exc

        created_user = await self._collection.find_one({"_id": result.inserted_id})
        if created_user is None:
            raise APIException("Failed to create user", status_code=500)
        return created_user

    async def get_user_by_email(self, email: str) -> dict[str, Any] | None:
        """Return a user by normalized email address."""
        return await self._collection.find_one({"email": email.lower()})

    async def get_user_by_id(self, user_id: str) -> dict[str, Any] | None:
        """Return a user by MongoDB ObjectId string."""
        if not ObjectId.is_valid(user_id):
            return None
        return await self._collection.find_one({"_id": ObjectId(user_id)})
