"""Endpoints to check what documents are loaded and search them."""

from pathlib import Path

from fastapi import APIRouter, Depends, Query

from app.config import Settings, get_settings
from app.documents import load_documents, search

router = APIRouter(tags=["documents"])


def _chunks(settings: Settings):
    return load_documents(Path(settings.documents_dir))


@router.get("/documents")
def list_documents(settings: Settings = Depends(get_settings)) -> dict:
    chunks = _chunks(settings)
    files: dict[str, int] = {}
    for chunk in chunks:
        files[chunk.source] = files.get(chunk.source, 0) + 1
    return {
        "folder": settings.documents_dir,
        "files": [
            {"name": name, "chunks": count}
            for name, count in sorted(files.items())
        ],
        "total_chunks": len(chunks),
    }


@router.get("/search")
def search_documents(
    q: str = Query(min_length=1),
    limit: int = Query(default=3, ge=1, le=10),
    settings: Settings = Depends(get_settings),
) -> dict:
    results = search(_chunks(settings), q, limit=limit)
    return {"query": q, "results": results}
