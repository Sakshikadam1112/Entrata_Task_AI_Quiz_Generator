"""Quiz response schemas."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, field_validator


class QuestionResponse(BaseModel):
    """Question returned to clients."""

    question_id: str
    question: str
    options: list[str]
    correct_answer: str
    explanation: str

    @field_validator("options")
    @classmethod
    def validate_options(cls, value: list[str]) -> list[str]:
        """Ensure each question has exactly four options."""
        if len(value) != 4:
            raise ValueError("Question must have exactly 4 options")
        return value


class QuizResponse(BaseModel):
    """Detailed quiz response."""

    id: str
    topic: str
    questions: list[QuestionResponse]
    created_by: str
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)

    @field_validator("questions")
    @classmethod
    def validate_questions(cls, value: list[QuestionResponse]) -> list[QuestionResponse]:
        """Ensure each MVP quiz contains exactly five questions."""
        if len(value) != 5:
            raise ValueError("Quiz must have exactly 5 questions")
        return value


class QuizSummaryResponse(BaseModel):
    """Compact quiz response for history and listing screens."""

    id: str
    topic: str
    total_questions: int = Field(..., ge=0)
    created_by: str
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
