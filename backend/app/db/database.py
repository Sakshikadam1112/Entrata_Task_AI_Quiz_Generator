"""MongoDB connection management."""

from typing import Any

from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase
from pymongo.errors import PyMongoError, ServerSelectionTimeoutError

from app.core.config import settings
from app.core.constants import DATABASE_CONNECTION_ERROR_MESSAGE
from app.core.logging import app_logger, error_logger


class MongoDB:
    """Manage the application's async MongoDB client and database handle."""

    client: AsyncIOMotorClient[Any] | None = None
    database: AsyncIOMotorDatabase[Any] | None = None

    async def connect(self) -> None:
        """Create the Motor client and verify connectivity."""
        if not settings.mongodb_url:
            raise RuntimeError("MONGODB_URL must be configured before starting the API")

        try:
            self.client = AsyncIOMotorClient(
                settings.mongodb_url,
                maxPoolSize=50,
                minPoolSize=5,
                serverSelectionTimeoutMS=5000,
                uuidRepresentation="standard",
            )
            await self.client.admin.command("ping")
            self.database = self.client[settings.database_name]
            from app.db.indexes import create_indexes

            await create_indexes(self.database)
            app_logger.info("Connected to MongoDB database '%s'", settings.database_name)
        except ServerSelectionTimeoutError as exc:
            error_logger.exception(DATABASE_CONNECTION_ERROR_MESSAGE)
            raise RuntimeError(DATABASE_CONNECTION_ERROR_MESSAGE) from exc
        except PyMongoError as exc:
            error_logger.exception("MongoDB initialization failed")
            raise RuntimeError(DATABASE_CONNECTION_ERROR_MESSAGE) from exc

    async def close(self) -> None:
        """Close the MongoDB client if it is open."""
        if self.client is not None:
            self.client.close()
            self.client = None
            self.database = None
            app_logger.info("MongoDB connection closed")

    def get_database(self) -> AsyncIOMotorDatabase[Any]:
        """Return the active database handle."""
        if self.database is None:
            raise RuntimeError("MongoDB database is not initialized")
        return self.database


mongodb = MongoDB()


async def connect_to_mongo() -> None:
    """Initialize MongoDB during application startup."""
    await mongodb.connect()


async def close_mongo_connection() -> None:
    """Close MongoDB during application shutdown."""
    await mongodb.close()


def get_database() -> AsyncIOMotorDatabase[Any]:
    """Return the MongoDB database instance for repositories."""
    return mongodb.get_database()
