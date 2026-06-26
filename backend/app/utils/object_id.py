"""MongoDB ObjectId helpers."""

from typing import Annotated, Any

from bson import ObjectId
from pydantic import BeforeValidator, PlainSerializer, WithJsonSchema


def validate_object_id(value: Any) -> ObjectId:
    """Convert supported values into a valid ObjectId."""
    if isinstance(value, ObjectId):
        return value
    if isinstance(value, str) and ObjectId.is_valid(value):
        return ObjectId(value)
    raise ValueError("Invalid ObjectId")


PyObjectId = Annotated[
    ObjectId,
    BeforeValidator(validate_object_id),
    PlainSerializer(lambda value: str(value), return_type=str),
    WithJsonSchema({"type": "string", "examples": ["65d4f7d8f4c0a4f8c0a1b2c3"]}),
]


def to_object_id(value: str | ObjectId) -> ObjectId:
    """Convert a string or ObjectId into an ObjectId."""
    return validate_object_id(value)


def object_id_or_none(value: str | ObjectId) -> ObjectId | None:
    """Return an ObjectId or None when the input is invalid."""
    try:
        return validate_object_id(value)
    except ValueError:
        return None
