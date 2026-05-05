"""Unit tests for app.config module."""

import pytest


class TestConfigDefaults:
    """Test Config class default values when no env vars are set."""

    def _clean_env(self, monkeypatch):
        """Remove all config-relevant env vars before importing Config."""
        for key in [
            "SECRET_KEY",
            "FLASK_DEBUG",
            "LLM_API_KEY",
            "LLM_BASE_URL",
            "LLM_MODEL_NAME",
            "ZEP_API_KEY",
            "OASIS_DEFAULT_MAX_ROUNDS",
            "REPORT_AGENT_MAX_TOOL_CALLS",
            "REPORT_AGENT_MAX_REFLECTION_ROUNDS",
            "REPORT_AGENT_TEMPERATURE",
        ]:
            monkeypatch.delenv(key, raising=False)

    def test_default_secret_key(self, monkeypatch):
        """SECRET_KEY defaults to 'mirofish-secret-key'."""
        self._clean_env(monkeypatch)
        from app.config import Config

        assert Config.SECRET_KEY == "mirofish-secret-key"

    def test_default_debug_true(self, monkeypatch):
        """DEBUG defaults to True when FLASK_DEBUG is not set."""
        self._clean_env(monkeypatch)
        from app.config import Config

        assert Config.DEBUG is True

    def test_debug_false_when_env_set(self, monkeypatch):
        """DEBUG is False when FLASK_DEBUG='false'."""
        self._clean_env(monkeypatch)
        monkeypatch.setenv("FLASK_DEBUG", "false")
        # Reimport to pick up new env
        import importlib

        import app.config

        importlib.reload(app.config)
        from app.config import Config

        assert Config.DEBUG is False
        importlib.reload(app.config)

    def test_llm_api_key_is_none_when_not_set(self, monkeypatch):
        """LLM_API_KEY is None when env var not set."""
        self._clean_env(monkeypatch)
        from app.config import Config

        assert Config.LLM_API_KEY is None

    def test_default_llm_base_url(self, monkeypatch):
        """LLM_BASE_URL defaults to OpenAI API."""
        self._clean_env(monkeypatch)
        from app.config import Config

        assert Config.LLM_BASE_URL == "https://api.openai.com/v1"

    def test_default_llm_model_name(self, monkeypatch):
        """LLM_MODEL_NAME defaults to gpt-4o-mini."""
        self._clean_env(monkeypatch)
        from app.config import Config

        assert Config.LLM_MODEL_NAME == "gpt-4o-mini"

    def test_allowed_extensions(self, monkeypatch):
        """ALLOWED_EXTENSIONS contains the expected set."""
        self._clean_env(monkeypatch)
        from app.config import Config

        assert Config.ALLOWED_EXTENSIONS == {"pdf", "md", "txt", "markdown"}

    def test_max_content_length_is_50mb(self, monkeypatch):
        """MAX_CONTENT_LENGTH is 50MB."""
        self._clean_env(monkeypatch)
        from app.config import Config

        assert Config.MAX_CONTENT_LENGTH == 50 * 1024 * 1024

    def test_oasis_twitter_actions_exist(self, monkeypatch):
        """OASIS_TWITTER_ACTIONS contains expected actions."""
        self._clean_env(monkeypatch)
        from app.config import Config

        assert "CREATE_POST" in Config.OASIS_TWITTER_ACTIONS
        assert "LIKE_POST" in Config.OASIS_TWITTER_ACTIONS
        assert "DO_NOTHING" in Config.OASIS_TWITTER_ACTIONS

    def test_oasis_reddit_actions_exist(self, monkeypatch):
        """OASIS_REDDIT_ACTIONS contains expected actions."""
        self._clean_env(monkeypatch)
        from app.config import Config

        assert "CREATE_POST" in Config.OASIS_REDDIT_ACTIONS
        assert "LIKE_POST" in Config.OASIS_REDDIT_ACTIONS
        assert "DO_NOTHING" in Config.OASIS_REDDIT_ACTIONS
        assert "CREATE_COMMENT" in Config.OASIS_REDDIT_ACTIONS


class TestConfigValidation:
    """Test Config.validate() method."""

    def _clean_env(self, monkeypatch):
        for key in [
            "SECRET_KEY",
            "FLASK_DEBUG",
            "LLM_API_KEY",
            "LLM_BASE_URL",
            "LLM_MODEL_NAME",
            "ZEP_API_KEY",
        ]:
            monkeypatch.delenv(key, raising=False)

    def test_validate_returns_error_when_api_key_missing(self, monkeypatch):
        """validate() returns error for missing LLM_API_KEY."""
        self._clean_env(monkeypatch)
        from app.config import Config

        errors = Config.validate()
        assert len(errors) >= 1
        assert any("LLM_API_KEY" in err for err in errors)

    def test_validate_passes_when_api_key_set(self, monkeypatch):
        """validate() returns empty list when LLM_API_KEY is set."""
        self._clean_env(monkeypatch)
        monkeypatch.setenv("LLM_API_KEY", "sk-test-key-12345")
        import importlib

        import app.config

        importlib.reload(app.config)
        from app.config import Config

        errors = Config.validate()
        # Should have no errors about API key
        assert not any("LLM_API_KEY" in err for err in errors)
        importlib.reload(app.config)


class TestConfigOverrides:
    """Test Config values can be overridden via env vars."""

    def _clean_env(self, monkeypatch):
        for key in [
            "SECRET_KEY",
            "FLASK_DEBUG",
            "LLM_API_KEY",
            "LLM_BASE_URL",
            "LLM_MODEL_NAME",
            "OASIS_DEFAULT_MAX_ROUNDS",
        ]:
            monkeypatch.delenv(key, raising=False)

    def test_secret_key_override(self, monkeypatch):
        """SECRET_KEY can be overridden via env var."""
        self._clean_env(monkeypatch)
        monkeypatch.setenv("SECRET_KEY", "my-custom-secret")
        import importlib

        import app.config

        importlib.reload(app.config)
        from app.config import Config

        assert Config.SECRET_KEY == "my-custom-secret"
        importlib.reload(app.config)

    def test_llm_base_url_override(self, monkeypatch):
        """LLM_BASE_URL can be overridden via env var."""
        self._clean_env(monkeypatch)
        monkeypatch.setenv("LLM_BASE_URL", "https://custom-api.example.com/v1")
        import importlib

        import app.config

        importlib.reload(app.config)
        from app.config import Config

        assert Config.LLM_BASE_URL == "https://custom-api.example.com/v1"
        importlib.reload(app.config)

    def test_llm_model_name_override(self, monkeypatch):
        """LLM_MODEL_NAME can be overridden via env var."""
        self._clean_env(monkeypatch)
        monkeypatch.setenv("LLM_MODEL_NAME", "deepseek-v4")
        import importlib

        import app.config

        importlib.reload(app.config)
        from app.config import Config

        assert Config.LLM_MODEL_NAME == "deepseek-v4"
        importlib.reload(app.config)

    def test_oasis_max_rounds_override(self, monkeypatch):
        """OASIS_DEFAULT_MAX_ROUNDS can be overridden via env var."""
        self._clean_env(monkeypatch)
        monkeypatch.setenv("OASIS_DEFAULT_MAX_ROUNDS", "25")
        import importlib

        import app.config

        importlib.reload(app.config)
        from app.config import Config

        assert Config.OASIS_DEFAULT_MAX_ROUNDS == 25
        importlib.reload(app.config)
