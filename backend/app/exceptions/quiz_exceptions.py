"""Custom exceptions for quiz workflows."""

from fastapi import status

from app.exceptions.base_exception import APIException


class QuizGenerationFailedException(APIException):
    """Raised when a quiz cannot be generated."""

    def __init__(self, message: str = "Unable to generate quiz at the moment.") -> None:
        super().__init__(message=message, status_code=status.HTTP_502_BAD_GATEWAY)


class QuizNotFoundException(APIException):
    """Raised when a quiz cannot be found."""

    def __init__(self, message: str = "Quiz not found") -> None:
        super().__init__(message=message, status_code=status.HTTP_404_NOT_FOUND)


class InvalidQuizTopicException(APIException):
    """Raised when a quiz topic is invalid."""

    def __init__(self, message: str = "Invalid quiz topic") -> None:
        super().__init__(message=message, status_code=status.HTTP_422_UNPROCESSABLE_ENTITY)
