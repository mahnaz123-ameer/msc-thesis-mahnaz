from datetime import date, datetime, timedelta, timezone

import pytest
from arrow.api import get
from arrow import Arrow


def test_get_no_args_returns_utc_now():
    before = datetime.now(timezone.utc)
    result = get()
    after = datetime.now(timezone.utc)
    assert isinstance(result, Arrow)
    assert result.utcoffset() == timedelta(0)
    assert before - timedelta(seconds=1) <= result.datetime <= after + timedelta(seconds=1)


def test_get_with_tzinfo_keyword_only():
    result = get(tzinfo="US/Pacific")
    assert isinstance(result, Arrow)
    assert result.tzinfo is not None
    now_utc = datetime.now(timezone.utc)
    assert abs((result.datetime - now_utc).total_seconds()) < 5


def test_get_with_tzinfo_object():
    tz = timezone(timedelta(hours=5))
    result = get(tzinfo=tz)
    assert result.utcoffset() == timedelta(hours=5)


def test_get_from_iso_string():
    result = get("2013-05-05T12:30:45")
    assert (result.year, result.month, result.day) == (2013, 5, 5)
    assert (result.hour, result.minute, result.second) == (12, 30, 45)
    assert result.utcoffset() == timedelta(0)


def test_get_from_iso_string_with_offset():
    result = get("2013-05-05T12:30:45+02:00")
    assert result.utcoffset() == timedelta(hours=2)


def test_get_from_string_with_format():
    result = get("05/05/2013 12:30", "MM/DD/YYYY HH:mm")
    assert result.datetime.replace(tzinfo=None) == datetime(2013, 5, 5, 12, 30)


def test_get_from_timestamp_int():
    result = get(0)
    assert result.datetime == datetime(1970, 1, 1, tzinfo=timezone.utc)


def test_get_from_timestamp_float():
    result = get(1.5)
    assert result.timestamp() == pytest.approx(1.5)


def test_get_from_naive_datetime_assumes_utc():
    result = get(datetime(2020, 1, 2, 3, 4, 5))
    assert result.utcoffset() == timedelta(0)
    assert result.datetime.replace(tzinfo=None) == datetime(2020, 1, 2, 3, 4, 5)


def test_get_from_aware_datetime_keeps_tz():
    dt = datetime(2020, 1, 2, 3, 4, 5, tzinfo=timezone(timedelta(hours=-3)))
    result = get(dt)
    assert result.utcoffset() == timedelta(hours=-3)


def test_get_from_date():
    result = get(date(2021, 12, 25))
    assert (result.year, result.month, result.day) == (2021, 12, 25)
    assert (result.hour, result.minute) == (0, 0)


def test_get_from_components():
    result = get(2013, 5, 5)
    assert result.datetime.replace(tzinfo=None) == datetime(2013, 5, 5)


def test_get_from_arrow_returns_equal_copy():
    original = get(2013, 5, 5, 12)
    result = get(original)
    assert result == original


def test_get_with_tzinfo_and_string():
    result = get("2013-05-05 12:30:45", tzinfo="US/Pacific")
    assert result.hour == 12
    assert result.utcoffset() == timedelta(hours=-7)


def test_get_normalize_whitespace():
    result = get("2013-05-05   12:30:45", "YYYY-MM-DD HH:mm:ss", normalize_whitespace=True)
    assert result.datetime.replace(tzinfo=None) == datetime(2013, 5, 5, 12, 30, 45)


def test_get_without_normalize_whitespace_fails_on_extra_spaces():
    with pytest.raises(ValueError):
        get("2013-05-05   12:30:45", "YYYY-MM-DD HH:mm:ss")


def test_get_invalid_string_raises_value_error():
    with pytest.raises(ValueError):
        get("not a date")


def test_get_invalid_date_components_raise_value_error():
    with pytest.raises(ValueError):
        get(2013, 13, 1)


def test_get_none_raises_type_error():
    with pytest.raises(TypeError):
        get(None)


def test_get_unsupported_type_raises_type_error():
    with pytest.raises(TypeError):
        get(object())


def test_get_invalid_tzinfo_string_raises():
    with pytest.raises(Exception):
        get(tzinfo="Not/AZone")
