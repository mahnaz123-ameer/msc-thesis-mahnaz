import datetime
import pytest
from arrow.util import normalize_timestamp


def _max_ts():
    try:
        return datetime.datetime.max.timestamp()
    except (OverflowError, ValueError, OSError):
        return datetime.datetime(3000, 1, 1, 23, 59, 59, 999999).timestamp()


def test_normalize_timestamp_seconds_unchanged():
    assert normalize_timestamp(0) == 0
    assert normalize_timestamp(1700000000.5) == 1700000000.5
    assert normalize_timestamp(-1000.0) == -1000.0


def test_normalize_timestamp_milliseconds():
    max_ts = _max_ts()
    ms_ts = max_ts * 10 + 123.0
    assert normalize_timestamp(ms_ts) == pytest.approx(ms_ts / 1000)


def test_normalize_timestamp_microseconds():
    max_ts = _max_ts()
    us_ts = max_ts * 1000 + 5000.0
    assert normalize_timestamp(us_ts) == pytest.approx(us_ts / 1_000_000)


def test_normalize_timestamp_too_large():
    max_ts = _max_ts()
    too_large = max_ts * 1_000_000 + 1.0
    with pytest.raises(ValueError, match="too large"):
        normalize_timestamp(too_large)


def test_normalize_timestamp_invalid_type():
    with pytest.raises(TypeError):
        normalize_timestamp("1700000000")
