"""Score submitted quiz answers."""

from typing import Any

from app.exceptions.quiz_submission_exceptions import InvalidAnswerException
from app.models.quiz_attempt import AttemptAnswer
from app.schemas.quiz_submission import SubmittedAnswer


class ScoringService:
    """Calculate quiz scores from persisted quiz documents and submitted answers."""

    def calculate_score(
        self,
        quiz: dict[str, Any],
        user_answers: list[SubmittedAnswer],
    ) -> tuple[int, list[AttemptAnswer]]:
        """Return the numeric score and attempt answers for persistence."""
        questions = quiz.get("questions", [])
        question_map = {question["question_id"]: question for question in questions}
        submitted_ids = {answer.question_id for answer in user_answers}
        expected_ids = set(question_map)

        if submitted_ids != expected_ids:
            raise InvalidAnswerException("Answers must match all quiz questions")

        attempt_answers: list[AttemptAnswer] = []
        score = 0
        for answer in user_answers:
            question = question_map[answer.question_id]
            is_correct = answer.selected_answer == question["correct_answer"]
            if is_correct:
                score += 1
            attempt_answers.append(
                AttemptAnswer(
                    question_id=answer.question_id,
                    selected_answer=answer.selected_answer,
                    is_correct=is_correct,
                ),
            )

        return score, attempt_answers
