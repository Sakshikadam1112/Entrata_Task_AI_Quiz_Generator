"""Schemas for quiz feedback responses."""

from pydantic import BaseModel, ConfigDict, Field


class QuestionFeedback(BaseModel):
    """Detailed feedback for a submitted answer."""

    question_id: str = Field(..., examples=["a9f1f2a8-7c0f-4c6a-bab7-6f2d58a8a777"])
    question: str = Field(..., examples=["What is a neural network?"])
    selected_answer: str = Field(..., examples=["A computing system inspired by neurons"])
    correct_answer: str = Field(..., examples=["A computing system inspired by neurons"])
    is_correct: bool = Field(..., examples=[True])
    explanation: str = Field(
        ...,
        examples=["Neural networks are computing systems inspired by biological neurons."],
    )

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "question_id": "a9f1f2a8-7c0f-4c6a-bab7-6f2d58a8a777",
                "question": "What is a neural network?",
                "selected_answer": "A computing system inspired by biological neurons",
                "correct_answer": "A computing system inspired by biological neurons",
                "is_correct": True,
                "explanation": (
                    "Neural networks are computing systems inspired by biological neurons."
                ),
            },
        },
    )
