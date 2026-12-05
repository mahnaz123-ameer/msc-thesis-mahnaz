import sys
from unittest.mock import patch
import pytest

from rich.console import detect_legacy_windows


def test_detect_legacy_windows_non_windows():
    """Test that legacy windows detection returns False when not on Windows."""
    with patch("rich.console.WINDOWS", False):
        assert detect_legacy_windows() is False


@patch("rich.console.get_windows_console_features")
def test_detect_legacy_windows_modern_windows(mock_get_features):
    """Test that legacy windows detection returns False on Windows when VT features are supported."""
    mock_features = mock_get_features.return_value
    mock_features.vt = True

    with patch("rich.console.WINDOWS", True):
        assert detect_legacy_windows() is False


@patch("rich.console.get_windows_console_features")
def test_detect_legacy_windows_true_legacy_windows(mock_get_features):
    """Test that legacy windows detection returns True on Windows when VT features are not supported."""
    mock_features = mock_get_features.return_value
    mock_features.vt = False

    with patch("rich.console.WINDOWS", True):
        assert detect_legacy_windows() is True
