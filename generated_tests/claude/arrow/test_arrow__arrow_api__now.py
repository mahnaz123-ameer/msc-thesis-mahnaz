from datetime import datetime, timedelta, timezone, tzinfo

import pytest
from arrow.api import now
from arrow import Arrow


def test_now_returns_arrow_instance():
    assert isinstance(now(), Arrow)


def test_now_default_is_current_time():
    before = datetime.now(timezone.utc)
    result = now()
    after = datetime.now(timezone.utc)
    assert before - timedelta(seconds=1) <= result.datetime <= after + timedelta(seconds=1)


def test_now_default_has_tzinfo():
    result = now()
    assert result.tzinfo is not None
    assert isinstance(result.tzinfo, tzinfo)


def test_now_default_uses_local_offset():
    result = now()
    local_offset = datetime.now().astimezone().utcoffset()
    assert result.utcoffset() == local_offset


def test_now_none_same_as_default():
    a = now(None)
    b = now()
    assert a.utcoffset() == b.utcoffset()
    assert abs((b - a).total_seconds()) < 5


def test_now_utc_string():
    result = now("UTC")
    assert result.utcoffset() == timedelta(0)


def test_now_named_timezone_string():
    result = now("Asia/Tokyo")
    assert result.utcoffset() == timedelta(hours=9)


def test_now_offset_string():
    result = now("+05:00")
    assert result.utcoffset() == timedelta(hours=5)


def test_now_negative_offset_string():
    result = now("-03:30")
    assert result.utcoffset() == -timedelta(hours=3, minutes=30)


def test_now_tzinfo_object():
    tz = timezone(timedelta(hours=2))
    result = now(tz)
    assert result.utcoffset() == timedelta(hours=2)


def test_now_different_timezones_same_instant():
    a = now("UTC")
    b = now("Asia/Tokyo")
    assert abs((b - a).total_seconds()) < 5


def test_now_local_string():
    result = now("local")
    assert result.utcoffset() == datetime.now().astimezone().utcoffset()


def test_now_successive_calls_non_decreasing():
    first = now("UTC")
    second = now("UTC")
    assert second >= first


def test_now_invalid_timezone_string_raises():
    with pytest.raises(Exception):
        now("Invalid/Timezone_Name")


def test_now_garbage_string_raises_value_error():
    with pytest.raises(ValueError):
        now("not a timezone !!")


def test_now_invalid_type_raises():
    with pytest.raises((TypeError, ValueError, AttributeError)):
        now(12345)


def test_now_too_many_args_raises_type_error():
    with pytest.raises(TypeError):
        now("UTC", "extra")
