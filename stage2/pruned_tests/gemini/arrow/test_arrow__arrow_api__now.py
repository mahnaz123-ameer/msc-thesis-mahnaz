from datetime import timezone, tzinfo
from unittest.mock import patch
import pytest

from arrow.api import now
from arrow.arrow import Arrow


def test_now_default():
    """Test calling now() without arguments returns an Arrow object."""
    result = now()
    assert isinstance(result, Arrow)


def test_now_with_string_timezone():
    """Test calling now() with a valid timezone string."""
    result = now("US/Pacific")
    assert isinstance(result, Arrow)
    assert result.tzinfo is not None


def test_now_with_tzinfo_timezone():
    """Test calling now() with a tzinfo object."""
    result = now(timezone.utc)
    assert isinstance(result, Arrow)
    assert result.tzinfo == timezone.utc


def test_now_with_none():
    """Test calling now() explicitly with None."""
    result = now(None)
    assert isinstance(result, Arrow)


def test_now_with_invalid_timezone_type():
    """Test calling now() with an invalid timezone type raises a TypeError or ValueError."""
    with pytest.raises((TypeError, ValueError)):
        now(12345)  # type: ignore


def test_now_with_invalid_timezone_string():
    """Test calling now() with an unrecognized timezone string raises a ValueError."""
    with pytest.raises(ValueError):
        now("Invalid/Timezone")


@patch("arrow.factory.ArrowFactory.now")
def test_now_delegation(mock_factory_now):
    """Test that now() correctly delegates the call to the underlying factory."""
    mock_arrow = Arrow(2023, 1, 1)
    mock_factory_now.return_value = mock_arrow

    result = now("UTC")

    mock_factory_now.assert_called_once_with("UTC")
    assert result == mock_arrow
