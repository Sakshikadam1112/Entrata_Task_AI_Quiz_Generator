"""Small shared repository helpers."""

from typing import Any

from bson import ObjectId

from app.utils.object_id import object_id_or_none


class BaseRepository:
    """Common helpers for MongoDB repositories."""

    @staticmethod
    def _to_object_id(value: str | ObjectId) -> ObjectId | None:
        """Safely convert a value to ObjectId."""
        return object_id_or_none(value)

    @staticmethod
    def _stringify_id(document: dict[str, Any] | None) -> dict[str, Any] | None:
        """Convert a MongoDB document _id field to an id string."""
        if document is None:
            return None

        serialized = dict(document)
        serialized["id"] = str(serialized.pop("_id"))
        return serialized
