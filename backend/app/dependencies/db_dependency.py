"""Database dependencies for FastAPI routes and services."""

from typing import Any

from motor.motor_asyncio import AsyncIOMotorDatabase

from app.db.database import get_database


async def get_db() -> AsyncIOMotorDatabase[Any]:
    """Provide the active MongoDB database instance."""
    return get_database()
