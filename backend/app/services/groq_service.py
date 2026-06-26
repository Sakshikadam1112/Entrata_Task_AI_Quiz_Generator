"""Compatibility exports for Groq AI service."""

from app.services.ai.groq_service import GroqQuizService, get_groq_quiz_service

__all__ = ["GroqQuizService", "get_groq_quiz_service"]
