"""Schemas for Wikipedia retrieval context."""

from pydantic import BaseModel, ConfigDict, Field, field_validator


class WikipediaContext(BaseModel):
    """Cleaned Wikipedia context ready for LLM prompt injection."""

    title: str = Field(..., examples=["Artificial neural network"])
    summary: str = Field(..., examples=["Artificial neural networks are computing systems..."])
    content: str = Field(..., examples=["Title:\nArtificial neural network\n\nSummary:\n..."])
    url: str = Field(..., examples=["https://en.wikipedia.org/wiki/Artificial_neural_network"])
    source: str = Field(default="Wikipedia")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "title": "Artificial neural network",
                "summary": "Artificial neural networks are computing systems inspired by biological neural networks.",
                "content": "Title:\nArtificial neural network\n\nSummary:\n...\n\nReference Content:\n...",
                "url": "https://en.wikipedia.org/wiki/Artificial_neural_network",
                "source": "Wikipedia",
            },
        },
    )

    @field_validator("title", "summary", "content", "url", "source")
    @classmethod
    def validate_required_text(cls, value: str) -> str:
        """Ensure required text fields are non-empty."""
        normalized = value.strip()
        if not normalized:
            raise ValueError("Field is required")
        return normalized
