"""Custom exceptions for quiz submission workflows."""

from fastapi import status

from app.exceptions.base_exception import APIException


class QuizSubmissionException(APIException):
    """Base exception for quiz submission failures."""

    def __init__(
        self,
        message: str = "Quiz submission failed",
        status_code: int = status.HTTP_400_BAD_REQUEST,
    ) -> None:
        super().__init__(message=message, status_code=status_code)


class QuizNotFoundException(QuizSubmissionException):
    """Raised when the submitted quiz cannot be found."""

    def __init__(self, message: str = "Quiz not found") -> None:
        super().__init__(message=message, status_code=status.HTTP_404_NOT_FOUND)


class QuizAttemptNotFoundException(QuizSubmissionException):
    """Raised when a quiz attempt cannot be found."""

    def __init__(self, message: str = "Quiz attempt not found") -> None:
        super().__init__(message=message, status_code=status.HTTP_404_NOT_FOUND)


class InvalidAnswerException(QuizSubmissionException):
    """Raised when submitted answers are invalid for a quiz."""

    def __init__(self, message: str = "Invalid quiz answers") -> None:
        super().__init__(message=message, status_code=status.HTTP_422_UNPROCESSABLE_ENTITY)


class UnauthorizedQuizAccessException(QuizSubmissionException):
    """Raised when a user tries to access another user's quiz or attempt."""

    def __init__(self, message: str = "Unauthorized quiz access") -> None:
        super().__init__(message=message, status_code=status.HTTP_403_FORBIDDEN)
