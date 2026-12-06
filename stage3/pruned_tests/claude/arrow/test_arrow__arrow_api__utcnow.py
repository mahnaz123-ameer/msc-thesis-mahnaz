from datetime import datetime, timedelta, timezone

import pytest
from arrow.api import utcnow
from arrow import Arrow


def test_utcnow_returns_arrow_instance():
    assert isinstance(utcnow(), Arrow)


def test_utcnow_has_zero_offset():
    assert utcnow().utcoffset() == timedelta(0)


def test_utcnow_tzinfo_is_set():
    assert utcnow().tzinfo is not None


def test_utcnow_is_current_time():
    before = datetime.now(timezone.utc)
    result = utcnow()
    after = datetime.now(timezone.utc)
    assert before - timedelta(seconds=1) <= result.datetime <= after + timedelta(seconds=1)


def test_utcnow_matches_timestamp():
    result = utcnow()
    assert abs(result.timestamp() - datetime.now(timezone.utc).timestamp()) < 5


def test_utcnow_successive_calls_non_decreasing():
    first = utcnow()
    second = utcnow()
    assert second >= first


def test_utcnow_returns_new_object_each_call():
    assert utcnow() is not utcnow()


def test_utcnow_datetime_property_is_aware():
    dt = utcnow().datetime
    assert isinstance(dt, datetime)
    assert dt.tzinfo is not None
    assert dt.utcoffset() == timedelta(0)


def test_utcnow_naive_is_close_to_system_utc():
    naive = utcnow().naive
    system = datetime.now(timezone.utc).replace(tzinfo=None)
    assert abs((system - naive).total_seconds()) < 5


def test_utcnow_rejects_positional_argument():
    with pytest.raises(TypeError):
        utcnow("UTC")


def test_utcnow_rejects_keyword_argument():
    with pytest.raises(TypeError):
        utcnow(tz="UTC")
