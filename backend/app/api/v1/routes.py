"""FastAPI v1 REST routes matching PRD Section 8.3."""

from __future__ import annotations

import shutil
from fastapi import APIRouter, Depends, HTTPException, Query, Request

from app.config import settings
from app.models.schemas import (
    CatalogResponse,
    ComponentStatus,
    CourseGraphResponse,
    HealthResponse,
    PlanGenerateRequest,
    PlanGenerateResponse,
    ReadinessCompareRequest,
    ReadinessCompareResponse,
    TopicExploreRequest,
    TopicExploreResponse,
    WhatIfRequest,
    WhatIfResponse,
)
from app.providers.base import ReasoningProvider
from app.providers.live_provider import LiveReasoningProvider
from app.reasoning.prolog_engine import find_swipl_binary
from app.repositories.catalog import CatalogRepository

router = APIRouter(prefix="/api/v1", tags=["Study Path Planner v1"])


def get_catalog(request: Request) -> CatalogRepository:
    return request.app.state.catalog


def get_provider(request: Request) -> ReasoningProvider:
    return request.app.state.provider


def _check_neo4j(catalog: CatalogRepository) -> ComponentStatus:
    if not settings.neo4j_enabled:
        return ComponentStatus(
            status="mock",
            detail=f"Reading live curriculum directly from {catalog.data_dir} (set NEO4J_ENABLED=true to connect to Bolt)",
        )
    try:
        from neo4j import GraphDatabase

        driver = GraphDatabase.driver(
            settings.neo4j_uri,
            auth=(settings.neo4j_user, settings.neo4j_password),
        )
        driver.verify_connectivity()
        driver.close()
        return ComponentStatus(status="ok", detail=f"Connected to {settings.neo4j_uri}")
    except Exception as exc:  # pragma: no cover - depends on live Neo4j container
        return ComponentStatus(status="unavailable", detail=str(exc))


def _check_python_module(mod_name: str, label: str, is_live: bool) -> ComponentStatus:
    try:
        __import__(mod_name)
        return ComponentStatus(status="ok" if is_live else "mock", detail=f"{label} installed")
    except ImportError:
        return ComponentStatus(
            status="mock" if not is_live else "fallback",
            detail=f"{label} managed by Layer 2 (using deterministic mock/fallback)",
        )


@router.get("/health", response_model=HealthResponse)
def health_check(
    catalog: CatalogRepository = Depends(get_catalog),
    provider: ReasoningProvider = Depends(get_provider),
) -> HealthResponse:
    is_live = isinstance(provider, LiveReasoningProvider) and provider.is_live_ready
    swipl_path = find_swipl_binary()
    components = {
        "neo4j": _check_neo4j(catalog),
        "gds": ComponentStatus(
            status="ok" if is_live else "mock",
            detail="DAG longestPath & bottleneck reach active (GDS + Cypher fallback)",
        ),
        "prolog": ComponentStatus(
            status="ok" if (is_live and swipl_path) else ("fallback" if is_live else "mock"),
            detail=(
                f"SWI-Prolog live at {swipl_path}"
                if swipl_path
                else "rules.pl FOL evaluator active (install swipl or run Docker for native SWI-Prolog)"
            ),
        ),
        "sympy": _check_python_module("sympy", "SymPy CNF", is_live),
        "z3": _check_python_module("z3", "Z3 MaxSMT Solver", is_live),
    }

    overall = "ok" if not catalog.has_cycles else "degraded"
    return HealthResponse(
        status=overall,  # type: ignore[arg-type]
        reasoning_mode=settings.reasoning_mode,
        components=components,
        graph_stats=catalog.graph_stats(),
    )


@router.get("/catalog", response_model=CatalogResponse)
def get_catalog_metadata(
    catalog: CatalogRepository = Depends(get_catalog),
) -> CatalogResponse:
    return catalog.to_catalog_response()


@router.post("/plan/generate", response_model=PlanGenerateResponse)
def generate_study_plan(
    payload: PlanGenerateRequest,
    provider: ReasoningProvider = Depends(get_provider),
) -> PlanGenerateResponse:
    return provider.generate_plan(payload)


@router.post("/plan/what-if", response_model=WhatIfResponse)
def simulate_what_if(
    payload: WhatIfRequest,
    provider: ReasoningProvider = Depends(get_provider),
) -> WhatIfResponse:
    return provider.simulate_what_if(payload)


@router.post("/readiness/compare", response_model=ReadinessCompareResponse)
def compare_profession_readiness(
    payload: ReadinessCompareRequest,
    provider: ReasoningProvider = Depends(get_provider),
) -> ReadinessCompareResponse:
    return provider.compare_readiness(payload)


@router.get("/topics/{topic_id}/explore", response_model=TopicExploreResponse)
def explore_topic_get(
    topic_id: str,
    provider: ReasoningProvider = Depends(get_provider),
) -> TopicExploreResponse:
    try:
        return provider.explore_topic(topic_id=topic_id)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.post("/topics/{topic_id}/explore", response_model=TopicExploreResponse)
def explore_topic_with_transcript(
    topic_id: str,
    payload: TopicExploreRequest,
    provider: ReasoningProvider = Depends(get_provider),
) -> TopicExploreResponse:
    try:
        return provider.explore_topic(
            topic_id=topic_id,
            transcript=payload.transcript,
            skill_threshold=payload.skill_threshold,
            pass_threshold=payload.pass_threshold,
        )
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.get("/courses/{code}/graph", response_model=CourseGraphResponse)
def get_course_graph(
    code: str,
    profession_id: str | None = Query(default=None),
    provider: ReasoningProvider = Depends(get_provider),
) -> CourseGraphResponse:
    try:
        return provider.get_course_graph(course_code=code, profession_id=profession_id)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
