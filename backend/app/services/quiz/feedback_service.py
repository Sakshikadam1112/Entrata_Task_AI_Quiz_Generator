"""Build quiz feedback from stored quiz questions and attempts."""

from typing import Any

from app.schemas.feedback import QuestionFeedback


class FeedbackService:
    """Generate user-facing feedback without calling an LLM."""

    def generate_feedback(
        self,
        quiz: dict[str, Any],
        attempt_answers: list[dict[str, Any]],
    ) -> list[QuestionFeedback]:
        """Return per-question feedback from persisted quiz and attempt data."""
        question_map = {
            question["question_id"]: question
            for question in quiz.get("questions", [])
        }

        return [
            QuestionFeedback(
                question_id=answer["question_id"],
                question=question_map[answer["question_id"]]["question"],
                selected_answer=answer["selected_answer"],
                correct_answer=question_map[answer["question_id"]]["correct_answer"],
                is_correct=answer["is_correct"],
                explanation=question_map[answer["question_id"]]["explanation"],
            )
            for answer in attempt_answers
        ]
