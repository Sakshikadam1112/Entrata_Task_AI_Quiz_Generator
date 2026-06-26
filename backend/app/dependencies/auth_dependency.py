"""Compatibility exports for authentication dependencies."""

from app.dependencies.auth import get_current_active_user, get_current_user, oauth2_scheme

__all__ = ["get_current_active_user", "get_current_user", "oauth2_scheme"]
