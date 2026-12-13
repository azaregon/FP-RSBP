"""Provider factory selecting MockReasoningProvider or LiveReasoningProvider."""

from __future__ import annotations

from app.config import Settings
from app.providers.base import ReasoningProvider
from app.providers.live_provider import LiveReasoningProvider
from app.providers.mock_provider import MockReasoningProvider
from app.repositories.catalog import CatalogRepository


def create_reasoning_provider(
    settings: Settings,
    catalog: CatalogRepository,
) -> ReasoningProvider:
    if settings.reasoning_mode == "live":
        return LiveReasoningProvider(catalog)
    return MockReasoningProvider(catalog)
