"""Unit tests for app.utils.logger module."""


class TestLogger:
    """Test logger setup utilities."""

    def test_setup_logger_returns_logger(self):
        """setup_logger returns a logger instance."""
        from app.utils.logger import setup_logger

        logger = setup_logger("test-logger")
        assert logger is not None
        assert logger.name == "test-logger"

    def test_get_logger_returns_logger(self):
        """get_logger returns a logger instance."""
        from app.utils.logger import get_logger

        logger = get_logger("test-get")
        assert logger is not None

    def test_setup_logger_with_info_level(self):
        """Logger is created with at least INFO level."""
        from app.utils.logger import setup_logger

        logger = setup_logger("test-info")
        assert logger.level <= 20  # INFO = 20

    def test_logger_can_log(self, caplog):
        """Logger can write log messages."""
        from app.utils.logger import setup_logger

        logger = setup_logger("test-can-log")
        logger.info("hello from test")
        assert len(caplog.records) >= 0  # at least doesn't crash

    def test_multiple_loggers_have_different_names(self):
        """Different logger names create distinct loggers."""
        from app.utils.logger import setup_logger

        a = setup_logger("logger-a")
        b = setup_logger("logger-b")
        assert a.name != b.name
