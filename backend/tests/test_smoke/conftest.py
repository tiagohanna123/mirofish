"""
Pytest configuration for MiroFish backend smoke tests.
"""

import os

import pytest


@pytest.fixture
def app():
    """Create a Flask test app with no .env dependency."""
    # Load minimal test config before any app imports
    os.environ.setdefault("LLM_API_KEY", "test-key")
    os.environ.setdefault("ZEP_API_KEY", "test-zep-key")

    # Import here so sys.path manipulation from conftest isn't needed
    from app import create_app
    from app.config import Config

    class TestConfig(Config):
        TESTING = True
        DEBUG = False
        LLM_API_KEY = "test-key"
        ZEP_API_KEY = "test-zep-key"

    app_instance = create_app(TestConfig)
    app_instance.config.update(
        {
            "TESTING": True,
            "DEBUG": False,
        }
    )
    yield app_instance


@pytest.fixture
def client(app):
    """Flask test client."""
    return app.test_client()


@pytest.fixture
def runner(app):
    """Flask CLI runner."""
    return app.test_cli_runner()
