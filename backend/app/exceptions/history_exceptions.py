"""Custom exceptions for quiz history workflows."""

from fastapi import status

from app.exceptions.base_exception import APIException


class HistoryNotFoundException(APIException):
    """Raised when quiz history cannot be found."""

    def __init__(self, message: str = "Quiz history not found") -> None:
        super().__init__(message=message, status_code=status.HTTP_404_NOT_FOUND)


class AttemptNotFoundException(APIException):
    """Raised when an attempt cannot be found."""

    def __init__(self, message: str = "Attempt not found") -> None:
        super().__init__(message=message, status_code=status.HTTP_404_NOT_FOUND)


class UnauthorizedHistoryAccessException(APIException):
    """Raised when a user tries to access another user's history data."""

    def __init__(self, message: str = "Unauthorized access.") -> None:
        super().__init__(message=message, status_code=status.HTTP_403_FORBIDDEN)


class StatisticsException(APIException):
    """Raised when user statistics cannot be calculated."""

    def __init__(self, message: str = "Unable to calculate statistics") -> None:
        super().__init__(message=message, status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)
