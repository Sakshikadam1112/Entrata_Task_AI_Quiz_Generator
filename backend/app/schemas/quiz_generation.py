"""Schemas for quiz generation API responses."""

from pydantic import BaseModel, ConfigDict, Field, field_validator


class GenerateQuizRequest(BaseModel):
    """Request payload for generating a quiz from a topic."""

    topic: str = Field(..., min_length=3, max_length=100, examples=["Neural Networks"])

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "topic": "Neural Networks",
            },
        },
    )

    @field_validator("topic")
    @classmethod
    def validate_topic(cls, value: str) -> str:
        """Trim and validate topic text."""
        normalized = value.strip()
        if len(normalized) < 3:
            raise ValueError("Topic must be at least 3 characters long")
        if len(normalized) > 100:
            raise ValueError("Topic must be at most 100 characters long")
        return normalized


class GeneratedQuizQuestionResponse(BaseModel):
    """Question returned to the frontend before submission."""

    question_id: str
    question: str
    options: list[str]

    @field_validator("options")
    @classmethod
    def validate_options(cls, value: list[str]) -> list[str]:
        """Ensure exactly four answer options are returned."""
        if len(value) != 4:
            raise ValueError("Question must have exactly 4 options")
        return value


class GeneratedQuizDataResponse(BaseModel):
    """Quiz data returned after generation."""

    quiz_id: str
    topic: str
    questions: list[GeneratedQuizQuestionResponse]

    @field_validator("questions")
    @classmethod
    def validate_questions(cls, value: list[GeneratedQuizQuestionResponse]) -> list[GeneratedQuizQuestionResponse]:
        """Ensure exactly five questions are returned."""
        if len(value) != 5:
            raise ValueError("Quiz must have exactly 5 questions")
        return value


class GenerateQuizResponse(BaseModel):
    """Standard API response for quiz generation."""

    success: bool = True
    message: str = "Quiz generated successfully"
    data: GeneratedQuizDataResponse

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "success": True,
                "message": "Quiz generated successfully",
                "data": {
                    "quiz_id": "6871ab23f4c0a4f8c0a1b2c3",
                    "topic": "Neural Networks",
                    "questions": [
                        {
                            "question_id": "a9f1f2a8-7c0f-4c6a-bab7-6f2d58a8a777",
                            "question": "What is a neural network?",
                            "options": [
                                "A computing system inspired by biological neurons",
                                "A database indexing strategy",
                                "A network cable protocol",
                                "A type of operating system",
                            ],
                        }
                    ],
                },
            },
        },
    )
