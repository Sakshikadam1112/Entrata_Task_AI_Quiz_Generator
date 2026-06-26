"""Schemas for quiz submission and review APIs."""

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

from app.schemas.feedback import QuestionFeedback


class SubmittedAnswer(BaseModel):
    """A user's answer to one quiz question."""

    question_id: str = Field(..., examples=["a9f1f2a8-7c0f-4c6a-bab7-6f2d58a8a777"])
    selected_answer: str = Field(..., examples=["A computing system inspired by neurons"])

    @field_validator("question_id", "selected_answer")
    @classmethod
    def validate_required_text(cls, value: str) -> str:
        """Trim and require submitted answer text."""
        normalized = value.strip()
        if not normalized:
            raise ValueError("Field is required")
        return normalized


class QuizSubmitRequest(BaseModel):
    """Request body for submitting a quiz attempt."""

    quiz_id: str = Field(..., examples=["6871ab23f4c0a4f8c0a1b2c3"])
    answers: list[SubmittedAnswer] = Field(..., min_length=5, max_length=5)

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "quiz_id": "6871ab23f4c0a4f8c0a1b2c3",
                "answers": [
                    {
                        "question_id": "a9f1f2a8-7c0f-4c6a-bab7-6f2d58a8a777",
                        "selected_answer": "A computing system inspired by biological neurons",
                    },
                    {
                        "question_id": "1b1e9c82-10e0-4505-9e91-eec6dfbaf986",
                        "selected_answer": "Backpropagation",
                    },
                    {
                        "question_id": "3b4fd742-5af4-4a5f-a342-c26fd9ab2187",
                        "selected_answer": "Weights",
                    },
                    {
                        "question_id": "569bd3dd-2e46-41f1-8059-a8a7d3fe86fc",
                        "selected_answer": "Activation function",
                    },
                    {
                        "question_id": "f6f3335f-17ca-4db5-a198-18c6434b2c4a",
                        "selected_answer": "Training data",
                    },
                ],
            },
        },
    )

    @field_validator("quiz_id")
    @classmethod
    def validate_quiz_id(cls, value: str) -> str:
        """Trim and require quiz id."""
        normalized = value.strip()
        if not normalized:
            raise ValueError("quiz_id is required")
        return normalized

    @model_validator(mode="after")
    def validate_unique_questions(self) -> "QuizSubmitRequest":
        """Require exactly one answer per question."""
        question_ids = [answer.question_id for answer in self.answers]
        if len(set(question_ids)) != len(question_ids):
            raise ValueError("Every question_id must be unique")
        return self


class QuizSubmitData(BaseModel):
    """Data returned after a successful quiz submission."""

    attempt_id: str = Field(..., examples=["6871ad43f4c0a4f8c0a1b2d4"])
    score: int = Field(..., ge=0, examples=[4])
    total_questions: int = Field(..., gt=0, examples=[5])
    percentage: float = Field(..., ge=0, le=100, examples=[80])
    feedback: list[QuestionFeedback]


class QuizSubmitResponse(BaseModel):
    """Standard response for quiz submission."""

    success: bool = True
    message: str = "Quiz submitted successfully"
    data: QuizSubmitData

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "success": True,
                "message": "Quiz submitted successfully",
                "data": {
                    "attempt_id": "6871ad43f4c0a4f8c0a1b2d4",
                    "score": 4,
                    "total_questions": 5,
                    "percentage": 80,
                    "feedback": [],
                },
            },
        },
    )


class QuizAttemptReviewData(BaseModel):
    """Data returned when reviewing a previous attempt."""

    attempt_id: str = Field(..., examples=["6871ad43f4c0a4f8c0a1b2d4"])
    quiz_id: str = Field(..., examples=["6871ab23f4c0a4f8c0a1b2c3"])
    topic: str = Field(..., examples=["Neural Networks"])
    score: int = Field(..., ge=0, examples=[4])
    total_questions: int = Field(..., gt=0, examples=[5])
    percentage: float = Field(..., ge=0, le=100, examples=[80])
    feedback: list[QuestionFeedback]


class QuizAttemptReviewResponse(BaseModel):
    """Standard response for reviewing an attempt."""

    success: bool = True
    message: str = "Quiz attempt retrieved successfully"
    data: QuizAttemptReviewData
