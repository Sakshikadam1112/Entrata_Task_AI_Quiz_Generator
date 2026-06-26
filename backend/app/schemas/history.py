"""Schemas for quiz history and review APIs."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from app.schemas.feedback import QuestionFeedback


class HistoryItem(BaseModel):
    """One quiz attempt in the history list."""

    attempt_id: str = Field(..., examples=["6871ad43f4c0a4f8c0a1b2d4"])
    quiz_id: str = Field(..., examples=["6871ab23f4c0a4f8c0a1b2c3"])
    topic: str = Field(..., examples=["Neural Networks"])
    score: int = Field(..., ge=0, examples=[4])
    total_questions: int = Field(..., gt=0, examples=[5])
    percentage: float = Field(..., ge=0, le=100, examples=[80])
    submitted_at: datetime


class Pagination(BaseModel):
    """Pagination metadata for list responses."""

    page: int = Field(..., ge=1, examples=[1])
    limit: int = Field(..., ge=1, examples=[10])
    total: int = Field(..., ge=0, examples=[15])
    pages: int = Field(..., ge=0, examples=[2])


class HistoryData(BaseModel):
    """Paginated history payload."""

    items: list[HistoryItem]
    pagination: Pagination


class HistoryResponse(BaseModel):
    """Standard response for quiz history."""

    success: bool = True
    data: HistoryData

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "success": True,
                "data": {
                    "items": [
                        {
                            "attempt_id": "6871ad43f4c0a4f8c0a1b2d4",
                            "quiz_id": "6871ab23f4c0a4f8c0a1b2c3",
                            "topic": "Neural Networks",
                            "score": 4,
                            "total_questions": 5,
                            "percentage": 80,
                            "submitted_at": "2026-06-27T00:00:00Z",
                        },
                    ],
                    "pagination": {"page": 1, "limit": 10, "total": 15, "pages": 2},
                },
            },
        },
    )


class HistoryAttemptDetailsData(BaseModel):
    """Detailed attempt review payload."""

    attempt_id: str = Field(..., examples=["6871ad43f4c0a4f8c0a1b2d4"])
    quiz_id: str = Field(..., examples=["6871ab23f4c0a4f8c0a1b2c3"])
    topic: str = Field(..., examples=["Neural Networks"])
    score: int = Field(..., ge=0, examples=[4])
    total_questions: int = Field(..., gt=0, examples=[5])
    percentage: float = Field(..., ge=0, le=100, examples=[80])
    submitted_at: datetime
    feedback: list[QuestionFeedback]


class HistoryAttemptDetailsResponse(BaseModel):
    """Standard response for attempt review."""

    success: bool = True
    data: HistoryAttemptDetailsData


class DeleteAttemptData(BaseModel):
    """Delete attempt result payload."""

    attempt_id: str = Field(..., examples=["6871ad43f4c0a4f8c0a1b2d4"])
    deleted: bool = Field(..., examples=[True])


class DeleteAttemptResponse(BaseModel):
    """Standard response for deleting an attempt."""

    success: bool = True
    message: str = "Attempt deleted successfully"
    data: DeleteAttemptData
