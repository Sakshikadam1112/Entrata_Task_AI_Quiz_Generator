"""Database models for quizzes."""

from datetime import datetime

from bson import ObjectId
from pydantic import BaseModel, ConfigDict, Field, field_validator

from app.utils.object_id import PyObjectId


class Question(BaseModel):
    """Embedded quiz question document."""

    question_id: str
    question: str
    options: list[str]
    correct_answer: str
    explanation: str

    @field_validator("options")
    @classmethod
    def validate_options(cls, value: list[str]) -> list[str]:
        """Ensure each question has exactly four answer options."""
        if len(value) != 4:
            raise ValueError("Question must have exactly 4 options")
        return value

    @field_validator("correct_answer", "explanation")
    @classmethod
    def validate_required_text(cls, value: str) -> str:
        """Ensure required text fields are present."""
        normalized = value.strip()
        if not normalized:
            raise ValueError("Field is required")
        return normalized


class Quiz(BaseModel):
    """Quiz document stored in MongoDB."""

    id: PyObjectId | None = Field(default=None, alias="_id")
    topic: str
    questions: list[Question]
    created_by: PyObjectId
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
        json_encoders={ObjectId: str},
    )

    @field_validator("topic")
    @classmethod
    def validate_topic(cls, value: str) -> str:
        """Ensure the quiz topic is present."""
        normalized = value.strip()
        if not normalized:
            raise ValueError("Topic is required")
        return normalized

    @field_validator("questions")
    @classmethod
    def validate_questions(cls, value: list[Question]) -> list[Question]:
        """Ensure each MVP quiz contains exactly five questions."""
        if len(value) != 5:
            raise ValueError("Quiz must have exactly 5 questions")
        return value
