"""Unit tests for app.utils.retry module."""

import pytest


def _make_func(return_value="success", fail_count=0):
    """Create a real function (not Mock) that fails N times then succeeds."""
    calls = [0]

    def func(*args, **kwargs):
        calls[0] += 1
        if calls[0] <= fail_count:
            raise ValueError(f"fail attempt {calls[0]}")
        return return_value

    # Give it a proper __name__
    func.__name__ = f"test_func_fail{fail_count}_ret{return_value}"
    return func


class TestRetryWithBackoff:
    """Test retry_with_backoff decorator."""

    def test_success_on_first_call(self):
        """Returns result immediately on success."""
        from app.utils.retry import retry_with_backoff

        func = _make_func(return_value="success", fail_count=0)
        assert func() == "success"  # sanity check

        decorated = retry_with_backoff(max_retries=3)(func)
        result = decorated()

        assert result == "success"

    def test_retry_on_failure_then_succeed(self):
        """Retries on failure and succeeds eventually."""
        from app.utils.retry import retry_with_backoff

        func = _make_func(return_value="ok", fail_count=2)

        decorated = retry_with_backoff(max_retries=3, initial_delay=0.01)(func)
        result = decorated()

        assert result == "ok"

    def test_exhaust_retries(self):
        """Raises after exhausting all attempts."""
        from app.utils.retry import retry_with_backoff

        func = _make_func(fail_count=99)  # always fail

        decorated = retry_with_backoff(max_retries=2, initial_delay=0.01)(func)

        with pytest.raises(ValueError):
            decorated()

    def test_no_retry_on_success(self):
        """Doesn't retry after first success."""
        from app.utils.retry import retry_with_backoff

        func = _make_func(return_value="ok", fail_count=0)

        decorated = retry_with_backoff(max_retries=5, initial_delay=0.01)(func)
        result = decorated()

        assert result == "ok"
