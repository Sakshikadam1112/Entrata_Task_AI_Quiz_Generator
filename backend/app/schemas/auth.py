"""Authentication request and response schemas."""

import re

from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator

from app.schemas.user import UserResponse


class RegisterRequest(BaseModel):
    """Registration payload."""

    name: str = Field(..., min_length=2, examples=["John Doe"])
    email: EmailStr = Field(..., examples=["john@gmail.com"])
    password: str = Field(..., min_length=8, examples=["Password123"])

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "name": "John Doe",
                "email": "john@gmail.com",
                "password": "Password123",
            },
        },
    )

    @field_validator("name")
    @classmethod
    def validate_name(cls, value: str) -> str:
        """Normalize and validate the user's display name."""
        normalized = value.strip()
        if len(normalized) < 2:
            raise ValueError("Name must be at least 2 characters long")
        return normalized

    @field_validator("password")
    @classmethod
    def validate_password_strength(cls, value: str) -> str:
        """Ensure the password meets MVP strength requirements."""
        if len(value) < 8:
            raise ValueError("Password must be at least 8 characters long")
        if len(value.encode("utf-8")) > 72:
            raise ValueError("Password must be 72 bytes or fewer")
        if not re.search(r"[A-Z]", value):
            raise ValueError("Password must contain at least one uppercase letter")
        if not re.search(r"[a-z]", value):
            raise ValueError("Password must contain at least one lowercase letter")
        if not re.search(r"\d", value):
            raise ValueError("Password must contain at least one number")
        return value


class LoginRequest(BaseModel):
    """Login payload."""

    email: EmailStr = Field(..., examples=["john@gmail.com"])
    password: str = Field(..., min_length=1, examples=["Password123"])

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "email": "john@gmail.com",
                "password": "Password123",
            },
        },
    )


class AuthResponse(BaseModel):
    """Successful authentication response."""

    access_token: str
    token_type: str = "bearer"
    user: UserResponse

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
                "token_type": "bearer",
                "user": {
                    "id": "65d4f7d8f4c0a4f8c0a1b2c3",
                    "name": "John Doe",
                    "email": "john@gmail.com",
                    "created_at": "2026-06-26T18:00:00Z",
                    "updated_at": "2026-06-26T18:00:00Z",
                },
            },
        },
    )
