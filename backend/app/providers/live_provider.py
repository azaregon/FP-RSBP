"""LiveReasoningProvider plug-in adapter (Layer 2 -> Layer 3 integration seam).

When Bara merges `backend/app/reasoning/` (neo4j_client.py, prereq_cnf.py,
prolog_engine.py, planner_z3.py, planner_greedy.py) and sets
`REASONING_MODE=live`, this provider delegates to the live Neo4j + SWI-Prolog +
SymPy + Z3 pipeline while preserving the exact shared `ReasoningProvider`
contract and falling back gracefully to MockReasoningProvider if any Layer 2
module is not yet present.
"""

from __future__ import annotations

import logging
from typing import Any

from app.models.schemas import (
    CourseGraphResponse,
    Grade,
    PlanGenerateRequest,
    PlanGenerateResponse,
    ReadinessCompareRequest,
    ReadinessCompareResponse,
    TopicExploreResponse,
    TranscriptEntry,
    WhatIfRequest,
    WhatIfResponse,
)
from app.providers.mock_provider import MockReasoningProvider
from app.repositories.catalog import CatalogRepository

logger = logging.getLogger(__name__)


class LiveReasoningProvider:
    """Adapter bridging Layer 2 reasoning modules into the FastAPI backend."""

    mode: str = "live"

    def __init__(self, catalog: CatalogRepository) -> None:
        self.catalog = catalog
        self._fallback = MockReasoningProvider(catalog)
        self._live_engine: Any | None = None
        self._load_live_modules()

    def _load_live_modules(self) -> None:
        try:
            # Bara's Layer 2 package entry point (once merged into backend/app/reasoning/)
            from app.reasoning.engine import HybridReasoningEngine  # type: ignore[import-not-found]

            self._live_engine = HybridReasoningEngine(self.catalog)
            logger.info("Loaded live Layer 2 HybridReasoningEngine.")
        except ImportError:
            logger.warning(
                "Layer 2 module `app.reasoning.engine` not installed yet; "
                "LiveReasoningProvider will gracefully delegate to fallback engine."
            )
            self._live_engine = None

    @property
    def is_live_ready(self) -> bool:
        return self._live_engine is not None

    def generate_plan(self, req: PlanGenerateRequest) -> PlanGenerateResponse:
        if self._live_engine is not None:
            return self._live_engine.generate_plan(req)
        resp = self._fallback.generate_plan(req)
        resp.reasoning_trace.notes.append(
            "REASONING_MODE=live requested; awaiting Layer 2 `app.reasoning.engine` merge (using fallback)."
        )
        return resp

    def simulate_what_if(self, req: WhatIfRequest) -> WhatIfResponse:
        if self._live_engine is not None:
            return self._live_engine.simulate_what_if(req)
        return self._fallback.simulate_what_if(req)

    def compare_readiness(self, req: ReadinessCompareRequest) -> ReadinessCompareResponse:
        if self._live_engine is not None:
            return self._live_engine.compare_readiness(req)
        return self._fallback.compare_readiness(req)

    def explore_topic(
        self,
        topic_id: str,
        transcript: list[TranscriptEntry] | None = None,
        skill_threshold: Grade = "B",
        pass_threshold: Grade = "C",
    ) -> TopicExploreResponse:
        if self._live_engine is not None:
            return self._live_engine.explore_topic(
                topic_id=topic_id,
                transcript=transcript,
                skill_threshold=skill_threshold,
                pass_threshold=pass_threshold,
            )
        return self._fallback.explore_topic(
            topic_id=topic_id,
            transcript=transcript,
            skill_threshold=skill_threshold,
            pass_threshold=pass_threshold,
        )

    def get_course_graph(
        self,
        course_code: str,
        profession_id: str | None = None,
    ) -> CourseGraphResponse:
        if self._live_engine is not None:
            return self._live_engine.get_course_graph(course_code, profession_id)
        return self._fallback.get_course_graph(course_code, profession_id)
