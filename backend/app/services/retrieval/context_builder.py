"""Build LLM-ready context from Wikipedia data."""

from app.core.config import settings

MAX_CONTEXT_LENGTH = 4000


class WikipediaContextBuilder:
    """Format and truncate Wikipedia content for prompt injection."""

    def __init__(self, max_length: int | None = None) -> None:
        self._max_length = max_length or settings.wikipedia_max_content_length or MAX_CONTEXT_LENGTH

    def build(self, title: str, summary: str, reference_content: str) -> str:
        """Build a formatted context block that prioritizes summary content."""
        header = f"Title:\n{title.strip()}\n\nSummary:\n{summary.strip()}\n\nReference Content:\n"
        remaining_length = max(self._max_length - len(header), 0)

        truncated_reference = self._truncate_at_boundary(reference_content.strip(), remaining_length)
        context = f"{header}{truncated_reference}".strip()

        if len(context) > self._max_length:
            return self._truncate_at_boundary(context, self._max_length)
        return context

    @staticmethod
    def _truncate_at_boundary(value: str, max_length: int) -> str:
        """Truncate text near a sentence or word boundary."""
        if max_length <= 0:
            return ""
        if len(value) <= max_length:
            return value

        candidate = value[:max_length].rstrip()
        sentence_boundary = max(candidate.rfind(". "), candidate.rfind("\n"))
        if sentence_boundary > max_length * 0.6:
            return candidate[: sentence_boundary + 1].strip()

        word_boundary = candidate.rfind(" ")
        if word_boundary > max_length * 0.6:
            return candidate[:word_boundary].strip()

        return candidate.strip()
