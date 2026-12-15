"""FastAPI application entrypoint for Study Path Planner."""

from __future__ import annotations

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1.routes import router as v1_router
from app.config import Settings, settings as default_settings
from app.providers.factory import create_reasoning_provider
from app.repositories.catalog import CatalogRepository


def create_app(custom_settings: Settings | None = None) -> FastAPI:
    cfg = custom_settings or default_settings

    @asynccontextmanager
    async def lifespan(app: FastAPI):
        catalog = CatalogRepository(cfg.data_dir)
        provider = create_reasoning_provider(cfg, catalog)
        app.state.catalog = catalog
        app.state.provider = provider
        yield

    app = FastAPI(
        title=cfg.app_name,
        version=cfg.app_version,
        description=(
            "Knowledge-Based Study Path Planner API (RSBP / KBE Class D — ITS Informatics). "
            "Orchestrates curriculum knowledge graph, hybrid reasoning, explanations, "
            "multi-profession readiness, and interactive what-if failure simulation."
        ),
        lifespan=lifespan,
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=cfg.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(v1_router)

    @app.get("/", tags=["Root"])
    def root() -> dict[str, str]:
        return {
            "service": cfg.app_name,
            "version": cfg.app_version,
            "docs": "/docs",
            "health": "/api/v1/health",
        }

    return app


app = create_app()
