"""Authentication service containing business rules."""

from typing import Any

from fastapi import status
from jose import JWTError

from app.core.security import create_access_token, decode_access_token, hash_password, verify_password
from app.exceptions.base_exception import APIException
from app.repositories.user_repository import UserRepository
from app.schemas.auth import AuthResponse, LoginRequest, RegisterRequest
from app.schemas.user import UserResponse


class AuthService:
    """Application service for registration, login, and current-user lookup."""

    def __init__(self, user_repository: UserRepository) -> None:
        self._user_repository = user_repository

    async def register_user(self, payload: RegisterRequest) -> AuthResponse:
        """Register a new user, enforce email uniqueness, and return a JWT."""
        existing_user = await self._user_repository.get_user_by_email(payload.email)
        if existing_user is not None:
            raise APIException("Email already registered", status_code=status.HTTP_409_CONFLICT)

        user = await self._user_repository.create_user(
            name=payload.name,
            email=str(payload.email),
            hashed_password=hash_password(payload.password),
        )
        return self._build_auth_response(user)

    async def login_user(self, payload: LoginRequest) -> AuthResponse:
        """Authenticate an existing user and return a JWT."""
        user = await self._user_repository.get_user_by_email(payload.email)
        if user is None or not verify_password(payload.password, user["password"]):
            raise APIException(
                "Invalid email or password",
                status_code=status.HTTP_401_UNAUTHORIZED,
                headers={"WWW-Authenticate": "Bearer"},
            )

        return self._build_auth_response(user)

    async def get_current_user(self, token: str) -> UserResponse:
        """Validate a JWT and return its associated user."""
        credentials_exception = APIException(
            "Could not validate credentials",
            status_code=status.HTTP_401_UNAUTHORIZED,
            headers={"WWW-Authenticate": "Bearer"},
        )

        try:
            payload = decode_access_token(token)
            user_id = payload.get("sub")
            email = payload.get("email")
            if not isinstance(user_id, str) or not isinstance(email, str):
                raise credentials_exception
        except JWTError as exc:
            raise credentials_exception from exc

        user = await self._user_repository.get_user_by_id(user_id)
        if user is None or user.get("email") != email.lower():
            raise credentials_exception

        return self._to_user_response(user)

    def _build_auth_response(self, user: dict[str, Any]) -> AuthResponse:
        """Create an authentication response for a user document."""
        user_response = self._to_user_response(user)
        token = create_access_token(
            subject=user_response.id,
            extra_claims={"email": user_response.email},
        )
        return AuthResponse(access_token=token, user=user_response)

    @staticmethod
    def _to_user_response(user: dict[str, Any]) -> UserResponse:
        """Convert a MongoDB user document into a public API schema."""
        return UserResponse(
            id=str(user["_id"]),
            name=user["name"],
            email=user["email"],
            created_at=user["created_at"],
            updated_at=user["updated_at"],
        )
