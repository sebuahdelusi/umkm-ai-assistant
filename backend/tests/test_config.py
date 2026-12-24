from app.config import Settings


def test_default_settings_use_mock_llm() -> None:
    settings = Settings(_env_file=None)

    assert settings.llm_provider == "mock"
    assert settings.uses_mock_llm is True
    assert settings.max_tokens_per_conversation > 0
    assert settings.rate_limit_per_minute > 0
