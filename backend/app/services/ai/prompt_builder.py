"""Prompt builder for Groq quiz generation."""

from app.core.logging import app_logger


class QuizPromptBuilder:
    """Build prompts for structured quiz generation."""

    def build(self, topic: str, context: str | None = None) -> str:
        """Create a strict JSON-only quiz generation prompt."""
        app_logger.info("Building quiz generation prompt for topic '%s'", topic)

        context_section = (
            f"Use this Wikipedia context as the primary source:\n{context}\n"
            if context
            else "No external context was provided. Use reliable general knowledge.\n"
        )

        return f"""
You are generating a knowledge quiz for the topic: {topic}

{context_section}

Return valid JSON only. Do not include markdown, code fences, comments, or text outside JSON.

Generate EXACTLY 5 multiple-choice questions.
Each question MUST have EXACTLY 4 options.
Each question MUST have exactly 1 correct answer.
The correct_answer value MUST exactly match one of the options.
Each explanation MUST be clear and non-empty.
Avoid duplicate questions.
Avoid ambiguous answers.
Avoid trick questions.

The JSON object MUST match this exact shape:
{{
  "questions": [
    {{
      "question": "",
      "options": ["", "", "", ""],
      "correct_answer": "",
      "explanation": ""
    }}
  ]
}}
""".strip()
