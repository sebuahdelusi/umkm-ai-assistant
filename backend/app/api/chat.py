"""POST /chat, the endpoint the frontend will talk to."""

from pathlib import Path

from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field

from app.chat import answer_question
from app.config import Settings, get_settings
from app.documents import load_documents

router = APIRouter(tags=["chat"])


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=1000)


@router.post("/chat")
def chat(
    request: ChatRequest,
    settings: Settings = Depends(get_settings),
) -> dict:
    chunks = load_documents(Path(settings.documents_dir))
    return answer_question(chunks, request.message)
