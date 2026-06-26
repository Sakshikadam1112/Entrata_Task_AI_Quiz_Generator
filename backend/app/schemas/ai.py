"""Schemas for AI-generated quiz payloads."""

from pydantic import BaseModel, ConfigDict, Field, field_validator


class GenerateQuizRequest(BaseModel):
    """Input for generating a quiz with optional retrieval context."""

    topic: str = Field(..., min_length=1, examples=["Neural Networks"])
    context: str | None = Field(default=None, examples=["Optional Wikipedia context"])

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "topic": "Neural Networks",
                "context": "Optional Wikipedia text about neural networks.",
            },
        },
    )

    @field_validator("topic")
    @classmethod
    def validate_topic(cls, value: str) -> str:
        """Normalize and validate the requested topic."""
        normalized = value.strip()
        if not normalized:
            raise ValueError("Topic is required")
        return normalized

    @field_validator("context")
    @classmethod
    def normalize_context(cls, value: str | None) -> str | None:
        """Normalize optional context text."""
        if value is None:
            return None
        normalized = value.strip()
        return normalized or None


class GeneratedQuestion(BaseModel):
    """A single generated multiple-choice question."""

    question: str
    options: list[str]
    correct_answer: str
    explanation: str

    @field_validator("question", "correct_answer", "explanation")
    @classmethod
    def validate_required_text(cls, value: str) -> str:
        """Ensure required text fields are not empty."""
        normalized = value.strip()
        if not normalized:
            raise ValueError("Field is required")
        return normalized

    @field_validator("options")
    @classmethod
    def validate_options(cls, value: list[str]) -> list[str]:
        """Ensure each generated question has exactly four options."""
        normalized = [option.strip() for option in value if option.strip()]
        if len(normalized) != 4:
            raise ValueError("Question must have exactly 4 options")
        return normalized


class GeneratedQuizResponse(BaseModel):
    """Structured quiz returned by the AI integration layer."""

    questions: list[GeneratedQuestion]

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "questions": [
                    {
                        "question": "What is a neural network?",
                        "options": [
                            "A computing system inspired by biological neurons",
                            "A database indexing strategy",
                            "A network cable protocol",
                            "A type of operating system",
                        ],
                        "correct_answer": "A computing system inspired by biological neurons",
                        "explanation": "Neural networks are computing systems modeled loosely on connected neurons.",
                    }
                ]
            },
        },
    )
