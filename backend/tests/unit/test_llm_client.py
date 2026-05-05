"""Unit tests for app.utils.llm_client module."""

import json

import pytest


class TestLLMClientInit:
    """Test LLMClient.__init__."""

    def _clean_env(self):
        """Remove LLM-related env vars before each test."""
        import os

        for key in ["LLM_API_KEY", "LLM_BASE_URL", "LLM_MODEL_NAME"]:
            os.environ.pop(key, None)

    def test_init_with_explicit_api_key(self, mocker):
        """Init with explicit api_key, base_url, model."""
        self._clean_env()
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

    def test_init_with_defaults(self, mocker):
        """Init with defaults uses Config values when env vars are set."""
        import os

        self._clean_env()
        os.environ["LLM_API_KEY"] = "sk-default-key"
        os.environ["LLM_BASE_URL"] = "https://default.example.com"
        os.environ["LLM_MODEL_NAME"] = "default-model"
        # Force reimport of config module
        mocker.patch.dict("os.environ", {
            "LLM_API_KEY": "sk-default-key",
            "LLM_BASE_URL": "https://default.example.com",
            "LLM_MODEL_NAME": "default-model",
        }, clear=True)
        import importlib

        import app.config

        importlib.reload(app.config)

        mock_openai = mocker.patch("app.utils.llm_client.OpenAI")
        import importlib as il

        import app.utils.llm_client

        il.reload(app.utils.llm_client)
        from app.utils.llm_client import LLMClient

        client = LLMClient()
        assert client.api_key == "sk-default-key"
        assert client.base_url == "https://default.example.com"
        assert client.model == "default-model"
        mock_openai.assert_called_once()

    def test_init_raises_value_error_when_no_api_key(self, mocker):
        """Init raises ValueError when api_key is None and Config has none."""
        self._clean_env()
        mocker.patch.dict("os.environ", {}, clear=True)
        import importlib

        import app.config

        importlib.reload(app.config)

        import importlib as il

        import app.utils.llm_client

        il.reload(app.utils.llm_client)
        from app.utils.llm_client import LLMClient

        with pytest.raises(ValueError, match="LLM_API_KEY"):
            LLMClient()

    def test_init_raises_value_error_when_empty_api_key(self, mocker):
        """Init raises ValueError when api_key is empty string."""
        self._clean_env()
        mocker.patch.dict("os.environ", {"LLM_API_KEY": ""}, clear=True)
        import importlib

        import app.config

        importlib.reload(app.config)

        import importlib as il

        import app.utils.llm_client

        il.reload(app.utils.llm_client)
        from app.utils.llm_client import LLMClient

        with pytest.raises(ValueError, match="LLM_API_KEY"):
            LLMClient()


class TestLLMClientChat:
    """Test LLMClient.chat()."""

    def _setup_client(self, mocker):
        """Helper: create LLMClient with mocked OpenAI."""
        import os

        os.environ["LLM_API_KEY"] = "sk-test-key"
        mocker.patch.dict("os.environ", {"LLM_API_KEY": "sk-test-key"}, clear=True)
        import importlib

        import app.config

        importlib.reload(app.config)

        import importlib as il

        import app.utils.llm_client

        il.reload(app.utils.llm_client)
        from app.utils.llm_client import LLMClient

        mock_openai = mocker.patch("app.utils.llm_client.OpenAI")
        mock_client = mock_openai.return_value
        return LLMClient(), mock_client

    def test_chat_returns_content(self, mocker):
        """chat() returns response content correctly."""
        client, mock_client = self._setup_client(mocker)
        mock_response = mocker.MagicMock()
        mock_response.choices[0].message.content = "Hello, world!"
        mock_client.chat.completions.create.return_value = mock_response

        result = client.chat([{"role": "user", "content": "Hi"}])
        assert result == "Hello, world!"

    def test_chat_removes_think_block(self, mocker):
        """chat() strips <think>...</think> blocks from response."""
        client, mock_client = self._setup_client(mocker)
        mock_response = mocker.MagicMock()
        mock_response.choices[
            0
        ].message.content = "Let me think<think>I should be helpful</think>Here's my answer."
        mock_client.chat.completions.create.return_value = mock_response

        result = client.chat([{"role": "user", "content": "Think about this"}])
        assert "<think>" not in result
        assert "Here's my answer." in result

    def test_chat_removes_multiline_think_block(self, mocker):
        """chat() strips multi-line <think> blocks."""
        client, mock_client = self._setup_client(mocker)
        mock_response = mocker.MagicMock()
        mock_response.choices[0].message.content = (
            "<think>\nDeep reasoning...\nmore thinking\n</think>\nFinal answer"
        )
        mock_client.chat.completions.create.return_value = mock_response

        result = client.chat([{"role": "user", "content": "Hi"}])
        assert "<think>" not in result
        assert result == "Final answer"

    def test_chat_with_empty_think_block(self, mocker):
        """chat() handles empty <think></think> correctly."""
        client, mock_client = self._setup_client(mocker)
        mock_response = mocker.MagicMock()
        mock_response.choices[0].message.content = "<think></think>Result"
        mock_client.chat.completions.create.return_value = mock_response

        result = client.chat([{"role": "user", "content": "Hi"}])
        assert result == "Result"

    def test_chat_handles_empty_response(self, mocker):
        """chat() returns empty string for empty response."""
        client, mock_client = self._setup_client(mocker)
        mock_response = mocker.MagicMock()
        mock_response.choices[0].message.content = ""
        mock_client.chat.completions.create.return_value = mock_response

        result = client.chat([{"role": "user", "content": "Hi"}])
        assert result == ""

    def test_chat_handles_none_response(self, mocker):
        """chat() returns empty string for None response."""
        client, mock_client = self._setup_client(mocker)
        mock_response = mocker.MagicMock()
        mock_response.choices[0].message.content = None
        mock_client.chat.completions.create.return_value = mock_response

        result = client.chat([{"role": "user", "content": "Hi"}])
        assert result == ""

    def test_chat_passes_response_format_kwarg(self, mocker):
        """chat() passes response_format to OpenAI call."""
        client, mock_client = self._setup_client(mocker)
        mock_response = mocker.MagicMock()
        mock_response.choices[0].message.content = '{"key": "value"}'
        mock_client.chat.completions.create.return_value = mock_response

        client.chat(
            [{"role": "user", "content": "Hi"}],
            response_format={"type": "json_object"},
        )
        call_kwargs = mock_client.chat.completions.create.call_args[1]
        assert call_kwargs["response_format"] == {"type": "json_object"}

    def test_chat_with_custom_temperature(self, mocker):
        """chat() passes custom temperature to OpenAI call."""
        client, mock_client = self._setup_client(mocker)
        mock_response = mocker.MagicMock()
        mock_response.choices[0].message.content = "response"
        mock_client.chat.completions.create.return_value = mock_response

        client.chat([{"role": "user", "content": "Hi"}], temperature=0.1)
        call_kwargs = mock_client.chat.completions.create.call_args[1]
        assert call_kwargs["temperature"] == 0.1

    def test_chat_with_custom_max_tokens(self, mocker):
        """chat() passes custom max_tokens to OpenAI call."""
        client, mock_client = self._setup_client(mocker)
        mock_response = mocker.MagicMock()
        mock_response.choices[0].message.content = "response"
        mock_client.chat.completions.create.return_value = mock_response

        client.chat([{"role": "user", "content": "Hi"}], max_tokens=2048)
        call_kwargs = mock_client.chat.completions.create.call_args[1]
        assert call_kwargs["max_tokens"] == 2048

    def test_chat_no_think_block_in_normal_response(self, mocker):
        """chat() returns content unchanged when no think block."""
        client, mock_client = self._setup_client(mocker)
        mock_response = mocker.MagicMock()
        mock_response.choices[0].message.content = "This is a normal response."
        mock_client.chat.completions.create.return_value = mock_response

        result = client.chat([{"role": "user", "content": "Hi"}])
        assert result == "This is a normal response."

    def test_chat_strips_only_think_block_keeps_before_and_after(self, mocker):
        """chat() keeps text before and after think block."""
        client, mock_client = self._setup_client(mocker)
        mock_response = mocker.MagicMock()
        mock_response.choices[
            0
        ].message.content = "Prefix <think>ignore</think> Suffix"
        mock_client.chat.completions.create.return_value = mock_response

        result = client.chat([{"role": "user", "content": "Hi"}])
        assert result == "Prefix  Suffix"


class TestLLMClientChatJson:
    """Test LLMClient.chat_json()."""

    def _setup_client(self, mocker):
        """Helper: create LLMClient with mocked OpenAI."""
        import os

        os.environ["LLM_API_KEY"] = "sk-test-key"
        mocker.patch.dict("os.environ", {"LLM_API_KEY": "sk-test-key"}, clear=True)
        import importlib

        import app.config

        importlib.reload(app.config)

        import importlib as il

        import app.utils.llm_client

        il.reload(app.utils.llm_client)
        from app.utils.llm_client import LLMClient

        mock_openai = mocker.patch("app.utils.llm_client.OpenAI")
        mock_client = mock_openai.return_value
        return LLMClient(), mock_client

    def test_chat_json_parses_valid_json(self, mocker):
        """chat_json() parses valid JSON response."""
        client, mock_client = self._setup_client(mocker)
        mock_response = mocker.MagicMock()
        mock_response.choices[0].message.content = '{"name": "Test", "value": 42}'
        mock_client.chat.completions.create.return_value = mock_response

        result = client.chat_json([{"role": "user", "content": "Return JSON"}])
        assert result == {"name": "Test", "value": 42}

    def test_chat_json_strips_json_code_fences(self, mocker):
        """chat_json() strips ```json code fences."""
        client, mock_client = self._setup_client(mocker)
        mock_response = mocker.MagicMock()
        mock_response.choices[0].message.content = (
            '```json\n{"name": "Test", "value": 42}\n```'
        )
        mock_client.chat.completions.create.return_value = mock_response

        result = client.chat_json([{"role": "user", "content": "Return JSON"}])
        assert result == {"name": "Test", "value": 42}

    def test_chat_json_strips_code_fences_without_lang(self, mocker):
        """chat_json() strips ``` code fences without language specifier."""
        client, mock_client = self._setup_client(mocker)
        mock_response = mocker.MagicMock()
        mock_response.choices[0].message.content = (
            '```\n{"key": "value"}\n```'
        )
        mock_client.chat.completions.create.return_value = mock_response

        result = client.chat_json([{"role": "user", "content": "Return JSON"}])
        assert result == {"key": "value"}

    def test_chat_json_raises_value_error_on_invalid_json(self, mocker):
        """chat_json() raises ValueError on invalid JSON."""
        client, mock_client = self._setup_client(mocker)
        mock_response = mocker.MagicMock()
        mock_response.choices[0].message.content = "This is not JSON"
        mock_client.chat.completions.create.return_value = mock_response

        with pytest.raises(ValueError, match="JSON格式无效"):
            client.chat_json([{"role": "user", "content": "Return JSON"}])

    def test_chat_json_with_think_block(self, mocker):
        """chat_json() handles think blocks before JSON."""
        client, mock_client = self._setup_client(mocker)
        mock_response = mocker.MagicMock()
        mock_response.choices[0].message.content = (
            "<think>Let me construct the JSON</think>"
            '{"name": "Test", "value": 42}'
        )
        mock_client.chat.completions.create.return_value = mock_response

        result = client.chat_json([{"role": "user", "content": "Return JSON"}])
        assert result == {"name": "Test", "value": 42}

    def test_chat_json_with_think_block_and_code_fences(self, mocker):
        """chat_json() handles think blocks combined with code fences."""
        client, mock_client = self._setup_client(mocker)
        mock_response = mocker.MagicMock()
        mock_response.choices[0].message.content = (
            "<think>Building response</think>\n"
            '```json\n{"key": "value"}\n```'
        )
        mock_client.chat.completions.create.return_value = mock_response

        result = client.chat_json([{"role": "user", "content": "Return JSON"}])
        assert result == {"key": "value"}

    def test_chat_json_uses_lower_temperature_by_default(self, mocker):
        """chat_json() uses temperature=0.3 by default."""
        client, mock_client = self._setup_client(mocker)
        mock_response = mocker.MagicMock()
        mock_response.choices[0].message.content = '{"ok": true}'
        mock_client.chat.completions.create.return_value = mock_response

        client.chat_json([{"role": "user", "content": "Return JSON"}])
        call_kwargs = mock_client.chat.completions.create.call_args[1]
        assert call_kwargs["temperature"] == 0.3

    def test_chat_json_passes_custom_temperature(self, mocker):
        """chat_json() passes custom temperature to chat()."""
        client, mock_client = self._setup_client(mocker)
        mock_response = mocker.MagicMock()
        mock_response.choices[0].message.content = '{"ok": true}'
        mock_client.chat.completions.create.return_value = mock_response

        client.chat_json(
            [{"role": "user", "content": "Return JSON"}], temperature=0.7
        )
        call_kwargs = mock_client.chat.completions.create.call_args[1]
        assert call_kwargs["temperature"] == 0.7

    def test_chat_json_with_complex_nested_json(self, mocker):
        """chat_json() parses complex nested JSON."""
        client, mock_client = self._setup_client(mocker)
        data = {
            "entity_types": [
                {"name": "Person", "description": "A person"},
            ],
            "edge_types": [
                {"name": "WORKS_FOR", "source_targets": [{"source": "Person", "target": "Organization"}]},
            ],
        }
        mock_response = mocker.MagicMock()
        mock_response.choices[0].message.content = json.dumps(data)
        mock_client.chat.completions.create.return_value = mock_response

        result = client.chat_json([{"role": "user", "content": "Return JSON"}])
        assert result == data
