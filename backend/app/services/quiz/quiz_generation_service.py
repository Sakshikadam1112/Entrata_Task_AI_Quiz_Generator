"""Business service for quiz generation."""

from typing import Protocol

from app.core.logging import app_logger, error_logger
from app.exceptions.quiz_exceptions import InvalidQuizTopicException, QuizGenerationFailedException
from app.repositories.quiz_repository import QuizRepository
from app.schemas.ai import GeneratedQuizResponse
from app.schemas.quiz_generation import GenerateQuizResponse
from app.schemas.wikipedia import WikipediaContext
from app.services.quiz.quiz_mapper import QuizMapper


class AIQuizGenerator(Protocol):
    """Protocol for an AI quiz generator dependency."""

    async def generate_quiz(self, topic: str, context: str | None = None) -> GeneratedQuizResponse:
        """Generate a quiz from a topic and optional context."""


class WikipediaContextRetriever(Protocol):
    """Protocol for a Wikipedia context retriever dependency."""

    async def get_context(self, topic: str) -> WikipediaContext | None:
        """Return Wikipedia context for a topic, or None on fallback."""


class QuizGenerationService:
    """Coordinate topic validation, retrieval, AI generation, and persistence."""

    def __init__(
        self,
        quiz_repository: QuizRepository,
        groq_service: AIQuizGenerator,
        wikipedia_service: WikipediaContextRetriever,
        quiz_mapper: QuizMapper | None = None,
    ) -> None:
        self._quiz_repository = quiz_repository
        self._groq_service = groq_service
        self._wikipedia_service = wikipedia_service
        self._quiz_mapper = quiz_mapper or QuizMapper()

    async def generate_quiz(self, topic: str, user_id: str) -> GenerateQuizResponse:
        """Generate, persist, and return a safe quiz response."""
        normalized_topic = self._validate_topic(topic)
        app_logger.info("Generating quiz for user '%s' and topic '%s'", user_id, normalized_topic)

        try:
            wikipedia_context = await self._wikipedia_service.get_context(normalized_topic)
            context_text = wikipedia_context.content if wikipedia_context is not None else None
            app_logger.info(
                "Wikipedia retrieval for topic '%s': %s",
                normalized_topic,
                "context found" if context_text else "no context fallback",
            )

            generated_quiz = await self._groq_service.generate_quiz(
                topic=normalized_topic,
                context=context_text,
            )
            question_documents = self._quiz_mapper.ai_response_to_documents(generated_quiz)

            quiz_document = await self._quiz_repository.create_quiz(
                topic=normalized_topic,
                questions=question_documents,
                created_by=user_id,
            )

            app_logger.info(
                "Quiz '%s' created successfully for user '%s'",
                str(quiz_document["_id"]),
                user_id,
            )
            return self._quiz_mapper.quiz_document_to_generation_response(quiz_document)
        except InvalidQuizTopicException:
            raise
        except Exception as exc:
            error_logger.exception(
                "Quiz generation failed for user '%s' and topic '%s'",
                user_id,
                normalized_topic,
            )
            raise QuizGenerationFailedException() from exc

    @staticmethod
    def _validate_topic(topic: str) -> str:
        """Validate topic for service-level safety."""
        normalized = topic.strip()
        if len(normalized) < 3:
            raise InvalidQuizTopicException("Topic must be at least 3 characters long")
        if len(normalized) > 100:
            raise InvalidQuizTopicException("Topic must be at most 100 characters long")
        return normalized
