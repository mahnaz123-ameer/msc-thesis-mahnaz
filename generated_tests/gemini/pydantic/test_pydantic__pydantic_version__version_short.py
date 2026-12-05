from unittest.mock import patch
import pytest
from pydantic.version import version_short


def test_version_short_standard():
    """Test standard semantic versioning string (e.g., '2.1.1' -> '2.1')."""
    with patch("pydantic.version.VERSION", "2.1.1"):
        assert version_short() == "2.1"


def test_version_short_major_minor_only():
    """Test version string that already only has major and minor parts."""
    with patch("pydantic.version.VERSION", "3.10"):
        assert version_short() == "3.10"


def test_version_short_with_pre_release_suffix():
    """Test version string containing pre-release or build metadata suffixes."""
    with patch("pydantic.version.VERSION", "2.5.0-beta.1"):
        assert version_short() == "2.5"


def test_version_short_single_digit():
    """Test version string with only a major version component."""
    with patch("pydantic.version.VERSION", "2"):
        assert version_short() == "2"


def test_version_short_empty_string():
    """Test edge case with an empty version string."""
    with patch("pydantic.version.VERSION", ""):
        assert version_short() == ""


def test_version_short_many_parts():
    """Test version string with more than two dot-separated components."""
    with patch("pydantic.version.VERSION", "1.2.3.4.5"):
        assert version_short() == "1.2"
