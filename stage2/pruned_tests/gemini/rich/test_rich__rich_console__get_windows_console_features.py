import sys
from unittest.mock import patch
import pytest

from rich.console import get_windows_console_features
import rich.console


@pytest.fixture(autouse=True)
def reset_cached_features():
    """Reset the global cache of windows console features before and after each test."""
    original = rich.console._windows_console_features
    rich.console._windows_console_features = None
    yield
    rich.console._windows_console_features = original


def test_get_windows_console_features_cached():
    """Test that subsequent calls return the cached instance without calling the underlying function again."""
    mock_features = object()

    with patch("rich._windows.get_windows_console_features", return_value=mock_features) as mock_get:
        # First call should invoke the underlying function
        result1 = get_windows_console_features()
        assert result1 is mock_features
        mock_get.assert_called_once()

        # Second call should use the cache
        result2 = get_windows_console_features()
        assert result2 is mock_features
        # Call count should still be 1
        mock_get.assert_called_once()


def test_get_windows_console_features_not_cached():
    """Test the initial call when cache is None."""
    mock_features = "dummy_features_object"

    with patch("rich._windows.get_windows_console_features", return_value=mock_features) as mock_get:
        assert rich.console._windows_console_features is None
        result = get_windows_console_features()
        assert result == mock_features
        assert rich.console._windows_console_features == mock_features
        mock_get.assert_called_once()


def test_get_windows_console_features_platform_behavior():
    """Test integration with the underlying module (mocked to simulate windows vs non-windows environments)."""
    mock_features = {"vt": True, "truecolor": True}

    with patch("rich._windows.get_windows_console_features", return_value=mock_features):
        features = get_windows_console_features()
        assert features == mock_features
