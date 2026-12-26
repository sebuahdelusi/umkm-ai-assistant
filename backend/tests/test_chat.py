from pathlib import Path

from fastapi.testclient import TestClient

from app.config import Settings
from app.main import create_app

DATA_DIR = Path(__file__).resolve().parents[2] / "data" / "contoh-bengkel"


def make_client() -> TestClient:
    return TestClient(create_app(Settings(documents_dir=str(DATA_DIR))))


def test_price_question_answers_with_source():
    response = make_client().post(
        "/chat", json={"message": "berapa harga servis cvt?"}
    )
    assert response.status_code == 200
    body = response.json()
    assert "Rp90.000" in body["answer"]
    assert body["handoff"] is False
    assert body["sources"][0]["source"] == "02-layanan-dan-harga.md"


def test_unknown_question_hands_off():
    response = make_client().post(
        "/chat", json={"message": "bisa servis pesawat terbang?"}
    )
    body = response.json()
    assert body["handoff"] is True
    assert body["sources"] == []


def test_greeting():
    response = make_client().post("/chat", json={"message": "halo"})
    body = response.json()
    assert body["handoff"] is False
    assert "Bengkel Berkah Motor" in body["answer"]
