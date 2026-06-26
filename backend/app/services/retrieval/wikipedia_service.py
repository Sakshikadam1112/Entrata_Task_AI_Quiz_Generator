"""Async Wikipedia retrieval service for lightweight RAG context."""

import asyncio
import time
from typing import Any, Protocol
from urllib.parse import quote

import httpx
from fastapi import status

from app.core.config import settings
from app.core.logging import app_logger, error_logger
from app.exceptions.wikipedia_exceptions import (
    WikipediaException,
    WikipediaPageNotFoundException,
    WikipediaRateLimitException,
    WikipediaTimeoutException,
)
from app.schemas.wikipedia import WikipediaContext
from app.services.retrieval.content_cleaner import WikipediaContentCleaner
from app.services.retrieval.context_builder import WikipediaContextBuilder

MAX_RETRIES = 3


class AsyncHTTPClient(Protocol):
    """Minimal async HTTP client protocol for test doubles."""

    async def get(
        self,
        url: str,
        *,
        headers: dict[str, str] | None = None,
        params: dict[str, Any] | None = None,
    ) -> httpx.Response:
        """Send a GET request."""


class WikipediaRetrievalService:
    """Retrieve and format Wikipedia context for quiz generation."""

    def __init__(
        self,
        http_client: AsyncHTTPClient | None = None,
        content_cleaner: WikipediaContentCleaner | None = None,
        context_builder: WikipediaContextBuilder | None = None,
    ) -> None:
        self._owns_http_client = http_client is None
        self._http_client = http_client or httpx.AsyncClient(timeout=settings.wikipedia_timeout)
        self._content_cleaner = content_cleaner or WikipediaContentCleaner()
        self._context_builder = context_builder or WikipediaContextBuilder()

    async def search_topic(self, topic: str) -> str | None:
        """Find the most relevant Wikipedia page title for a topic."""
        normalized_topic = topic.strip()
        if not normalized_topic:
            return None

        app_logger.info("Searching Wikipedia topic '%s'", normalized_topic)

        direct_summary = await self._request_json_or_none(
            self._url(f"/page/summary/{quote(normalized_topic, safe='')}"),
            allow_not_found=True,
        )
        if direct_summary:
            title = direct_summary.get("title")
            if isinstance(title, str) and title.strip():
                app_logger.info("Wikipedia page found by summary lookup: '%s'", title)
                return title

        search_payload = await self._request_json_or_none(
            self._url("/search/page"),
            params={"q": normalized_topic, "limit": 1},
            allow_not_found=True,
        )
        pages = search_payload.get("pages", []) if search_payload else []
        if pages:
            title = pages[0].get("title")
            if isinstance(title, str) and title.strip():
                app_logger.info("Wikipedia page found by search: '%s'", title)
                return title

        return None

    async def get_summary(self, title: str) -> dict[str, Any] | None:
        """Fetch the Wikipedia page summary for a title."""
        payload = await self._request_json_or_none(
            self._url(f"/page/summary/{quote(title, safe='')}"),
            allow_not_found=True,
        )
        if payload is None:
            return None
        if payload.get("type") == "disambiguation":
            app_logger.info("Wikipedia page '%s' is a disambiguation page", title)
        return payload

    async def get_page_content(self, title: str) -> str:
        """Fetch additional Wikipedia page content and return cleaned text."""
        response_text = await self._request_text_or_none(
            self._url(f"/page/html/{quote(title, safe='')}"),
            allow_not_found=True,
        )
        if not response_text:
            return ""
        return self._content_cleaner.clean(response_text)

    async def get_context(self, topic: str) -> WikipediaContext | None:
        """Retrieve, clean, truncate, and format Wikipedia context for a topic."""
        try:
            page_title = await self.search_topic(topic)
            if page_title is None:
                return None

            summary_payload = await self.get_summary(page_title)
            if summary_payload is None:
                return None

            title = str(summary_payload.get("title") or page_title)
            summary = self._content_cleaner.clean(str(summary_payload.get("extract") or ""))
            if not summary:
                return None

            raw_url = summary_payload.get("content_urls", {}).get("desktop", {}).get("page")
            url = raw_url if isinstance(raw_url, str) else f"https://en.wikipedia.org/wiki/{quote(title)}"

            page_content = await self.get_page_content(title)
            context = self._context_builder.build(
                title=title,
                summary=summary,
                reference_content=page_content,
            )

            return WikipediaContext(
                title=title,
                summary=summary,
                content=context,
                url=url,
                source="Wikipedia",
            )
        except WikipediaPageNotFoundException:
            app_logger.info("No Wikipedia page found for topic '%s'", topic)
            return None
        except WikipediaException as exc:
            error_logger.warning("Wikipedia retrieval failed for topic '%s': %s", topic, exc)
            return None
        except Exception as exc:
            error_logger.exception("Unexpected Wikipedia retrieval failure for topic '%s'", topic)
            return None

    async def close(self) -> None:
        """Close the underlying HTTP client when owned by this service."""
        if self._owns_http_client and isinstance(self._http_client, httpx.AsyncClient):
            await self._http_client.aclose()

    async def _request_json_or_none(
        self,
        url: str,
        params: dict[str, Any] | None = None,
        allow_not_found: bool = False,
    ) -> dict[str, Any] | None:
        """Request JSON with retries and not-found fallback."""
        response = await self._request(url=url, params=params, allow_not_found=allow_not_found)
        if response is None:
            return None
        payload = response.json()
        return payload if isinstance(payload, dict) else None

    async def _request_text_or_none(
        self,
        url: str,
        allow_not_found: bool = False,
    ) -> str | None:
        """Request text with retries and not-found fallback."""
        response = await self._request(url=url, allow_not_found=allow_not_found)
        if response is None:
            return None
        return response.text

    async def _request(
        self,
        url: str,
        params: dict[str, Any] | None = None,
        allow_not_found: bool = False,
    ) -> httpx.Response | None:
        """Send a retryable request to Wikipedia."""
        headers = {"User-Agent": f"{settings.app_name}/{settings.app_version}"}
        last_error: Exception | None = None

        for attempt in range(1, MAX_RETRIES + 1):
            started_at = time.perf_counter()
            try:
                response = await self._http_client.get(url, headers=headers, params=params)
                duration_ms = (time.perf_counter() - started_at) * 1000
                app_logger.info("Wikipedia request completed in %.2fms", duration_ms)

                if response.status_code == status.HTTP_404_NOT_FOUND and allow_not_found:
                    return None
                if response.status_code == status.HTTP_429_TOO_MANY_REQUESTS:
                    raise WikipediaRateLimitException(
                        "Wikipedia rate limit exceeded",
                        status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                    )

                response.raise_for_status()
                return response
            except httpx.TimeoutException as exc:
                last_error = exc
                if attempt == MAX_RETRIES:
                    raise WikipediaTimeoutException(
                        "Wikipedia request timed out",
                        status_code=status.HTTP_504_GATEWAY_TIMEOUT,
                    ) from exc
            except WikipediaRateLimitException as exc:
                last_error = exc
                if attempt == MAX_RETRIES:
                    raise
            except httpx.HTTPStatusError as exc:
                last_error = exc
                if exc.response.status_code == status.HTTP_404_NOT_FOUND and allow_not_found:
                    return None
                if 400 <= exc.response.status_code < 500:
                    raise WikipediaException(
                        "Wikipedia request failed",
                        status_code=status.HTTP_502_BAD_GATEWAY,
                    ) from exc
            except httpx.HTTPError as exc:
                last_error = exc
                if attempt == MAX_RETRIES:
                    raise WikipediaException(
                        "Wikipedia API is unavailable",
                        status_code=status.HTTP_502_BAD_GATEWAY,
                    ) from exc

            await self._sleep_before_retry(attempt)

        raise WikipediaException(
            "Wikipedia request failed after retries",
            status_code=status.HTTP_502_BAD_GATEWAY,
        ) from last_error

    @staticmethod
    async def _sleep_before_retry(attempt: int) -> None:
        """Sleep with exponential backoff before retrying."""
        delay_seconds = 2 ** (attempt - 1)
        app_logger.info("Retrying Wikipedia request in %s seconds", delay_seconds)
        await asyncio.sleep(delay_seconds)

    @staticmethod
    def _url(path: str) -> str:
        """Build a Wikipedia REST API URL."""
        return f"{settings.wikipedia_api_base.rstrip('/')}/{path.lstrip('/')}"


_wikipedia_retrieval_service: WikipediaRetrievalService | None = None


def get_wikipedia_retrieval_service() -> WikipediaRetrievalService:
    """Return a singleton Wikipedia retrieval service."""
    global _wikipedia_retrieval_service
    if _wikipedia_retrieval_service is None:
        _wikipedia_retrieval_service = WikipediaRetrievalService()
    return _wikipedia_retrieval_service
