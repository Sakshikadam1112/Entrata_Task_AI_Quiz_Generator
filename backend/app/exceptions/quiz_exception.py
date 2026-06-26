"""Compatibility exports for quiz exceptions."""

from app.exceptions.quiz_exceptions import (
    InvalidQuizTopicException,
    QuizGenerationFailedException,
    QuizNotFoundException,
)

__all__ = ["InvalidQuizTopicException", "QuizGenerationFailedException", "QuizNotFoundException"]
