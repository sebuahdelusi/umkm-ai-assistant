"""Endpoint dasar untuk memastikan backend hidup.

Respons sengaja tidak memuat API key, kata sandi, atau URL database.
"""

from fastapi import APIRouter, Depends

from app import __version__
from app.config import Settings, get_settings

router = APIRouter(tags=["health"])


@router.get("/")
def root(settings: Settings = Depends(get_settings)) -> dict[str, str]:
    """Info layanan dan tautan ke dokumentasi API."""

    return {
        "service": settings.app_name,
        "version": __version__,
        "docs": "/docs",
        "health": "/health",
    }


@router.get("/health")
def health(settings: Settings = Depends(get_settings)) -> dict[str, str | bool]:
    """Status backend tanpa membocorkan rahasia konfigurasi."""

    return {
        "status": "ok",
        "service": settings.app_name,
        "version": __version__,
        "environment": settings.app_environment,
        "llm_provider": settings.llm_provider,
        "mock_llm": settings.uses_mock_llm,
    }
