from datetime import datetime
from arrow.api import utcnow
from arrow.arrow import Arrow
import pytest


def test_utcnow_returns_arrow_object():
    """Test that utcnow returns an instance of Arrow."""
    result = utcnow()
    assert isinstance(result, Arrow)


def test_utcnow_is_timezone_aware_utc():
    """Test that the returned Arrow object is in the UTC timezone."""
    result = utcnow()
    assert result.tzinfo is not None
    assert result.to("UTC").tzinfo.zone == "UTC" or result.tzinfo.utcoffset(None).total_seconds() == 0


def test_utcnow_is_close_to_current_time():
    """Test that the time returned is close to the actual current system time in UTC."""
    before = datetime.utcnow()
    result = utcnow().datetime
    after = datetime.utcnow()

    # Strip tzinfo for comparison with datetime.utcnow()
    result_naive = result.replace(tzinfo=None)

    assert before <= result_naive <= after


def test_utcnow_multiple_calls_are_unique():
    """Test that consecutive calls return advancing or equal timestamps."""
    t1 = utcnow()
    t2 = utcnow()
    assert t1 <= t2
