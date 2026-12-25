from pathlib import Path

from fastapi.testclient import TestClient

from app.config import Settings
from app.documents import load_documents, search, split_markdown
from app.main import create_app

DATA_DIR = Path(__file__).resolve().parents[2] / "data" / "contoh-bengkel"


def test_split_keeps_heading_with_text():
    chunks = split_markdown("# Harga\n\nServis ringan Rp75.000.\n", "x.md")
    assert len(chunks) == 1
    assert chunks[0].heading == "Harga"
    assert "Rp75.000" in chunks[0].text


def test_sample_documents_load():
    chunks = load_documents(DATA_DIR)
    sources = {chunk.source for chunk in chunks}
    assert len(sources) == 6
    assert len(chunks) >= 20


def test_search_finds_price():
    chunks = load_documents(DATA_DIR)
    results = search(chunks, "berapa harga servis cvt")
    assert results
    assert results[0]["source"] == "02-layanan-dan-harga.md"
    assert "Rp90.000" in results[0]["text"]


def test_search_unknown_topic_is_empty():
    chunks = load_documents(DATA_DIR)
    assert search(chunks, "jual pesawat terbang") == []


def test_search_endpoint():
    settings = Settings(documents_dir=str(DATA_DIR))
    client = TestClient(create_app(settings))
    response = client.get("/search", params={"q": "jam buka hari minggu"})
    assert response.status_code == 200
    results = response.json()["results"]
    assert results
    assert results[0]["source"] == "03-jam-operasional.md"
