"""Unit tests for app.utils.llm_client module."""


class TestLLMClientInit:
    """Test LLMClient.__init__."""

    def test_init_with_explicit_api_key(self, mocker):
        """Init with explicit api_key, base_url, model."""
        mock_openai = mocker.patch("app.utils.llm_client.OpenAI")
        from app.utils.llm_client import LLMClient

        client = LLMClient(
            api_key="sk-test-123",
            base_url="https://custom.example.com/v1",
            model="gpt-4o",
        )
        assert client.api_key == "sk-test-123"
        assert client.base_url == "https://custom.example.com/v1"
        assert client.model == "gpt-4o"
        mock_openai.assert_called_once_with(
            api_key="sk-test-123",
            base_url="https://custom.example.com/v1",
        )


class TestLLMClientChat:
    """Test LLMClient.chat()."""

    def _setup_client(self, mocker):
        """Helper: create LLMClient with mocked OpenAI."""
        import os

        os.environ["LLM_API_KEY"] = "sk-test-key"
        mocker.patch.dict("os.environ", {"LLM_API_KEY": "sk-test-key"}, clear=True)
        mocker.patch("app.utils.llm_client.OpenAI")
        from app.utils.llm_client import LLMClient

        return LLMClient(api_key="sk-test-key")
