"""Mapping helpers for quiz generation."""

from typing import Any
from uuid import uuid4

from app.schemas.ai import GeneratedQuizResponse
from app.schemas.quiz_generation import (
    GeneratedQuizDataResponse,
    GeneratedQuizQuestionResponse,
    GenerateQuizResponse,
)


class QuizMapper:
    """Map AI and database quiz structures into API-safe DTOs."""

    def ai_response_to_documents(self, generated_quiz: GeneratedQuizResponse) -> list[dict[str, Any]]:
        """Convert AI questions into MongoDB embedded question documents."""
        return [
            {
                "question_id": str(uuid4()),
                "question": question.question,
                "options": question.options,
                "correct_answer": question.correct_answer,
                "explanation": question.explanation,
            }
            for question in generated_quiz.questions
        ]

    def quiz_document_to_generation_response(self, quiz_document: dict[str, Any]) -> GenerateQuizResponse:
        """Convert a persisted quiz document into a safe generation response."""
        questions = [
            GeneratedQuizQuestionResponse(
                question_id=question["question_id"],
                question=question["question"],
                options=question["options"],
            )
            for question in quiz_document["questions"]
        ]

        data = GeneratedQuizDataResponse(
            quiz_id=str(quiz_document["_id"]),
            topic=quiz_document["topic"],
            questions=questions,
        )
        return GenerateQuizResponse(data=data)
