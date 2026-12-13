"""Shared ReasoningProvider interface (Bara <-> Adrian boundary).

Both MockReasoningProvider (Layer 3 parallel track) and LiveReasoningProvider
(Layer 2 Neo4j/Prolog/SymPy/Z3 integration) implement this exact Protocol.
"""

from __future__ import annotations

from typing import Protocol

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


class ReasoningProvider(Protocol):
    mode: str

    def generate_plan(self, req: PlanGenerateRequest) -> PlanGenerateResponse:
        ...

    def simulate_what_if(self, req: WhatIfRequest) -> WhatIfResponse:
        ...

    def compare_readiness(self, req: ReadinessCompareRequest) -> ReadinessCompareResponse:
        ...

    def explore_topic(
        self,
        topic_id: str,
        transcript: list[TranscriptEntry] | None = None,
        skill_threshold: Grade = "B",
        pass_threshold: Grade = "C",
    ) -> TopicExploreResponse:
        ...

    def get_course_graph(
        self,
        course_code: str,
        profession_id: str | None = None,
    ) -> CourseGraphResponse:
        ...
