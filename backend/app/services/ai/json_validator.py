"""Business-shape validation for generated quiz JSON."""

from fastapi import status

from app.core.logging import error_logger
from app.exceptions.ai_exceptions import InvalidAIResponseException
from app.schemas.ai import GeneratedQuizResponse


class GeneratedQuizValidator:
    """Validate AI quiz output beyond basic schema parsing."""

    def validate(self, quiz: GeneratedQuizResponse) -> GeneratedQuizResponse:
        """Validate generated quiz structure and content rules."""
        errors: list[str] = []

        if len(quiz.questions) != 5:
            errors.append("Quiz must contain exactly 5 questions")

        seen_questions: set[str] = set()
        for index, question in enumerate(quiz.questions, start=1):
            normalized_question = question.question.strip().lower()
            if normalized_question in seen_questions:
                errors.append(f"Question {index} duplicates another question")
            seen_questions.add(normalized_question)

            if len(question.options) != 4:
                errors.append(f"Question {index} must contain exactly 4 options")

            if question.correct_answer not in question.options:
                errors.append(f"Question {index} correct_answer must match one option exactly")

            if not question.explanation.strip():
                errors.append(f"Question {index} explanation is required")

        if errors:
            error_logger.warning("Generated quiz validation failed: %s", errors)
            raise InvalidAIResponseException(
                "AI response failed quiz validation",
                status_code=status.HTTP_502_BAD_GATEWAY,
                errors=errors,
            )

        return quiz
