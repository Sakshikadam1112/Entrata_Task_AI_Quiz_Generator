"""Schemas for quiz history statistics APIs."""

from pydantic import BaseModel, ConfigDict, Field


class UserStatisticsData(BaseModel):
    """Aggregated quiz statistics for a user."""

    total_attempts: int = Field(..., ge=0, examples=[12])
    average_score: float = Field(..., ge=0, examples=[3.7])
    highest_score: int = Field(..., ge=0, examples=[5])
    lowest_score: int = Field(..., ge=0, examples=[2])
    total_questions_answered: int = Field(..., ge=0, examples=[60])
    accuracy_percentage: float = Field(..., ge=0, le=100, examples=[74.0])


class UserStatisticsResponse(BaseModel):
    """Standard response for user quiz statistics."""

    success: bool = True
    data: UserStatisticsData

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "success": True,
                "data": {
                    "total_attempts": 12,
                    "average_score": 3.7,
                    "highest_score": 5,
                    "lowest_score": 2,
                    "total_questions_answered": 60,
                    "accuracy_percentage": 74.0,
                },
            },
        },
    )
