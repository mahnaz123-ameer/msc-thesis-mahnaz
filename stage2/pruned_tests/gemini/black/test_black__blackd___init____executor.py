from concurrent.futures import ProcessPoolExecutor
from unittest.mock import patch
import pytest

from blackd import executor


def test_executor_returns_process_pool_executor():
    """Test that executor returns an instance of ProcessPoolExecutor."""
    exec_instance = executor()
    try:
        assert isinstance(exec_instance, ProcessPoolExecutor)
    finally:
        # Clean up the executor to avoid resource warnings
        exec_instance.shutdown(wait=False)


def test_executor_is_cached():
    """Test that the @cache decorator works and returns the exact same instance on multiple calls."""
    exec1 = executor()
    exec2 = executor()
    try:
        assert exec1 is exec2
    finally:
        exec1.shutdown(wait=False)


@patch("blackd.ProcessPoolExecutor")
@patch("blackd.DEFAULT_WORKERS", 4)
def test_executor_uses_default_workers(mock_process_pool, mock_cache):
    """Test that ProcessPoolExecutor is instantiated with DEFAULT_WORKERS."""
    # Since executor is cached, we need to clear the cache or call it when mocked.
    # Alternatively, we can test the function logic by bypassing the cache if needed,
    # but here we test the integration/instantiation call.
    executor.cache_clear()
    try:
        executor()
        mock_process_pool.assert_called_once_with(max_workers=4)
    finally:
        executor.cache_clear()
