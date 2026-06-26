"""Wikipedia content cleanup utilities."""

import html
import re


class WikipediaContentCleaner:
    """Clean Wikipedia summary and article content for LLM context."""

    def clean(self, value: str) -> str:
        """Normalize raw Wikipedia text or HTML."""
        cleaned = html.unescape(value)
        cleaned = self._remove_html_tags(cleaned)
        cleaned = self._remove_citation_markers(cleaned)
        cleaned = self._remove_reference_noise(cleaned)
        cleaned = self._normalize_special_characters(cleaned)
        cleaned = self._normalize_whitespace(cleaned)
        return cleaned.strip()

    @staticmethod
    def _remove_html_tags(value: str) -> str:
        """Remove HTML tags and script/style blocks."""
        value = re.sub(r"<script[\s\S]*?</script>", " ", value, flags=re.IGNORECASE)
        value = re.sub(r"<style[\s\S]*?</style>", " ", value, flags=re.IGNORECASE)
        value = re.sub(r"<[^>]+>", " ", value)
        return value

    @staticmethod
    def _remove_citation_markers(value: str) -> str:
        """Remove common Wikipedia citation markers."""
        value = re.sub(r"\[\s*\d+\s*\]", "", value)
        value = re.sub(r"\[\s*citation needed\s*\]", "", value, flags=re.IGNORECASE)
        return value

    @staticmethod
    def _remove_reference_noise(value: str) -> str:
        """Remove obvious navigation/reference boilerplate."""
        value = re.sub(r"\bedit\b", " ", value, flags=re.IGNORECASE)
        value = re.sub(r"\bReferences\b[\s\S]*$", " ", value, flags=re.IGNORECASE)
        return value

    @staticmethod
    def _normalize_special_characters(value: str) -> str:
        """Normalize a few characters that commonly appear in Wikipedia text."""
        replacements = {
            "\u2018": "'",
            "\u2019": "'",
            "\u201c": '"',
            "\u201d": '"',
            "\u2013": "-",
            "\u2014": "-",
            "\xa0": " ",
        }
        for source, target in replacements.items():
            value = value.replace(source, target)
        return value

    @staticmethod
    def _normalize_whitespace(value: str) -> str:
        """Collapse excessive whitespace while preserving paragraph breaks."""
        value = re.sub(r"\r\n?", "\n", value)
        value = re.sub(r"[ \t]+", " ", value)
        value = re.sub(r"\n{3,}", "\n\n", value)
        value = re.sub(r" *\n *", "\n", value)
        return value
