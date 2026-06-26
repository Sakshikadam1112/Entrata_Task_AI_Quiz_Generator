"""Authentication dependencies for protected routes."""

from typing import Annotated, Any

from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer
from motor.motor_asyncio import AsyncIOMotorDatabase

from app.core.config import settings
from app.dependencies.db_dependency import get_db
from app.repositories.user_repository import UserRepository
from app.schemas.user import UserResponse
from app.services.auth_service import AuthService


oauth2_scheme = OAuth2PasswordBearer(tokenUrl=f"{settings.api_prefix}/auth/login")


async def get_current_user(
    token: Annotated[str, Depends(oauth2_scheme)],
    database: Annotated[AsyncIOMotorDatabase[Any], Depends(get_db)],
) -> UserResponse:
    """Resolve the authenticated user from a bearer token."""
    user_repository = UserRepository(database)
    auth_service = AuthService(user_repository)
    return await auth_service.get_current_user(token)


async def get_current_active_user(
    current_user: Annotated[UserResponse, Depends(get_current_user)],
) -> UserResponse:
    """Return the current active user.

    The MVP has no disabled-user flag yet, so every authenticated user is active.
    """
    return current_user
