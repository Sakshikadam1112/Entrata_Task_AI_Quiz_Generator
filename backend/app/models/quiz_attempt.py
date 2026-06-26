"""Database models for quiz attempts."""

from datetime import datetime

from bson import ObjectId
from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

from app.utils.object_id import PyObjectId


class AttemptAnswer(BaseModel):
    """Submitted answer for a single quiz question."""

    question_id: str
    selected_answer: str
    is_correct: bool

    @field_validator("question_id", "selected_answer")
    @classmethod
    def validate_required_text(cls, value: str) -> str:
        """Ensure required answer fields are present."""
        normalized = value.strip()
        if not normalized:
            raise ValueError("Field is required")
        return normalized


class QuizAttempt(BaseModel):
    """Quiz attempt document stored in MongoDB."""

    id: PyObjectId | None = Field(default=None, alias="_id")
    quiz_id: PyObjectId
    user_id: PyObjectId
    score: int = Field(..., ge=0)
    total_questions: int = Field(..., gt=0)
    answers: list[AttemptAnswer]
    submitted_at: datetime

    model_config = ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
        json_encoders={ObjectId: str},
    )

    @model_validator(mode="after")
    def validate_score(self) -> "QuizAttempt":
        """Ensure the score does not exceed the total question count."""
        if self.score > self.total_questions:
            raise ValueError("Score cannot exceed total_questions")
        return self
