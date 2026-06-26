"""User schemas exposed by the API."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class UserResponse(BaseModel):
    """Public user representation that never exposes password data."""

    id: str = Field(..., examples=["65d4f7d8f4c0a4f8c0a1b2c3"])
    name: str = Field(..., examples=["John Doe"])
    email: EmailStr = Field(..., examples=["john@gmail.com"])
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
