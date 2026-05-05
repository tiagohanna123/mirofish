"""Unit tests for app.config module."""


class TestConfigDefaults:
    """Test Config class default values."""

    def test_config_has_required_attributes(self):
        """Config has all expected attributes regardless of env."""
        from app.config import Config

        assert hasattr(Config, "SECRET_KEY")
        assert hasattr(Config, "DEBUG")
        assert hasattr(Config, "LLM_API_KEY")
        assert hasattr(Config, "LLM_BASE_URL")
        assert hasattr(Config, "LLM_MODEL_NAME")
        assert hasattr(Config, "ZEP_API_KEY")
        assert hasattr(Config, "MAX_CONTENT_LENGTH")
        assert hasattr(Config, "OASIS_TWITTER_ACTIONS")
        assert hasattr(Config, "OASIS_REDDIT_ACTIONS")

    def test_allowed_extensions(self):
        """ALLOWED_EXTENSIONS contains the expected set."""
        from app.config import Config

        assert {"pdf", "md", "txt", "markdown"} == Config.ALLOWED_EXTENSIONS

    def test_max_content_length_is_50mb(self):
        """MAX_CONTENT_LENGTH is 50MB."""
        from app.config import Config

        assert Config.MAX_CONTENT_LENGTH == 50 * 1024 * 1024

    def test_oasis_twitter_actions_exist(self):
        """OASIS_TWITTER_ACTIONS contains expected actions."""
        from app.config import Config

        assert "CREATE_POST" in Config.OASIS_TWITTER_ACTIONS
        assert "LIKE_POST" in Config.OASIS_TWITTER_ACTIONS
        assert "DO_NOTHING" in Config.OASIS_TWITTER_ACTIONS

    def test_oasis_reddit_actions_exist(self):
        """OASIS_REDDIT_ACTIONS contains expected actions."""
        from app.config import Config

        assert "CREATE_POST" in Config.OASIS_REDDIT_ACTIONS
        assert "LIKE_POST" in Config.OASIS_REDDIT_ACTIONS
        assert "DO_NOTHING" in Config.OASIS_REDDIT_ACTIONS
        assert "CREATE_COMMENT" in Config.OASIS_REDDIT_ACTIONS

    def test_debug_is_bool(self):
        """DEBUG is a boolean."""
        from app.config import Config

        assert isinstance(Config.DEBUG, bool)

    def test_report_agent_config(self):
        """Report Agent config has sane defaults."""
        from app.config import Config

        assert isinstance(Config.REPORT_AGENT_MAX_TOOL_CALLS, int)
        assert Config.REPORT_AGENT_MAX_TOOL_CALLS >= 1
        assert isinstance(Config.REPORT_AGENT_MAX_REFLECTION_ROUNDS, int)
        assert Config.REPORT_AGENT_MAX_REFLECTION_ROUNDS >= 1
        assert isinstance(Config.REPORT_AGENT_TEMPERATURE, float)


class TestConfigValidate:
    """Test Config.validate() method."""

    def test_validate_returns_list(self):
        """validate() returns a list."""
        from app.config import Config

        errors = Config.validate()
        assert isinstance(errors, list)
