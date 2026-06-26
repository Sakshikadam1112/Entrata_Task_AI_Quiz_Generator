"""Quiz attempt response schemas."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator


class AttemptAnswerResponse(BaseModel):
    """Submitted answer returned to clients."""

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


class QuizAttemptResponse(BaseModel):
    """Detailed quiz attempt response."""

    id: str
    quiz_id: str
    user_id: str
    score: int = Field(..., ge=0)
    total_questions: int = Field(..., gt=0)
    answers: list[AttemptAnswerResponse]
    submitted_at: datetime

    model_config = ConfigDict(from_attributes=True)

    @model_validator(mode="after")
    def validate_score(self) -> "QuizAttemptResponse":
        """Ensure the score does not exceed the total question count."""
        if self.score > self.total_questions:
            raise ValueError("Score cannot exceed total_questions")
        return self
