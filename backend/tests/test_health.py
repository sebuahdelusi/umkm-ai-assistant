from fastapi.testclient import TestClient
from pydantic import SecretStr

from app.config import Settings
from app.main import create_app


def make_client() -> TestClient:
    settings = Settings(
        app_environment="test",
        llm_provider="mock",
        llm_api_key=SecretStr("rahasia-uji"),
        admin_password=SecretStr("kata-sandi-uji"),
    )
    return TestClient(create_app(settings))


def test_root_points_to_docs_and_health() -> None:
    response = make_client().get("/")

    assert response.status_code == 200
    body = response.json()
    assert body["service"] == "UMKM AI Assistant"
    assert body["docs"] == "/docs"
    assert body["health"] == "/health"


def test_health_reports_mock_mode_without_secrets() -> None:
    response = make_client().get("/health")

    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"
    assert body["environment"] == "test"
    assert body["llm_provider"] == "mock"
    assert body["mock_llm"] is True
    assert "rahasia-uji" not in response.text
    assert "kata-sandi-uji" not in response.text
