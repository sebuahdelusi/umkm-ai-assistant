"""Titik masuk aplikasi FastAPI."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app import __version__
from app.api.chat import router as chat_router
from app.api.documents import router as documents_router
from app.api.health import router as health_router
from app.config import Settings, get_settings


def create_app(settings: Settings | None = None) -> FastAPI:
    """Buat aplikasi. Pengaturan dapat diganti saat pengujian."""

    active_settings = settings or get_settings()

    app = FastAPI(
        title=active_settings.app_name,
        description=(
            "Asisten AI untuk usaha kecil yang menjawab dari dokumen "
            "usaha dengan sitasi, mencatat booking, dan menyerahkan "
            "percakapan ke manusia bila diperlukan."
        ),
        version=__version__,
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=active_settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Tes dapat menyuntikkan pengaturan sendiri lewat dependency ini.
    app.dependency_overrides[get_settings] = lambda: active_settings
    app.include_router(health_router)
    app.include_router(documents_router)
    app.include_router(chat_router)

    return app


app = create_app()
