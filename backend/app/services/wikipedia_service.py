"""Compatibility exports for Wikipedia retrieval service."""

from app.services.retrieval.wikipedia_service import (
    WikipediaRetrievalService,
    get_wikipedia_retrieval_service,
)

__all__ = ["WikipediaRetrievalService", "get_wikipedia_retrieval_service"]
