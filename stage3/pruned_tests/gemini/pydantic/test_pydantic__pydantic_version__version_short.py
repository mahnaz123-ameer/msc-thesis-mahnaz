from unittest.mock import patch
import pytest
from pydantic.version import version_short


def test_version_short_standard():
    """Test standard semantic versioning string (e.g., '2.1.1' -> '2.1')."""
    with patch("pydantic.version.VERSION", "2.1.1"):
        assert version_short() == "2.1"










