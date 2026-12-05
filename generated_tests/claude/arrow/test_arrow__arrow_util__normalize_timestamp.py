import pytest
from arrow.util import normalize_timestamp


def test_seconds_unchanged():
    assert normalize_timestamp(1591161115) == 1591161115


def test_float_seconds_unchanged():
    assert normalize_timestamp(1591161115.5) == 1591161115.5


def test_zero_unchanged():
    assert normalize_timestamp(0) == 0


def test_negative_unchanged():
    assert normalize_timestamp(-1591161115) == -1591161115


def test_milliseconds_converted():
    assert normalize_timestamp(1591161115000) == pytest.approx(1591161115.0)


def test_milliseconds_with_fraction():
    assert normalize_timestamp(1591161115123) == pytest.approx(1591161115.123)


def test_microseconds_converted():
    assert normalize_timestamp(1591161115000000) == pytest.approx(1591161115.0)


def test_microseconds_with_fraction():
    assert normalize_timestamp(1591161115123456) == pytest.approx(1591161115.123456)


def test_ms_and_us_agree():
    assert normalize_timestamp(1591161115000) == pytest.approx(normalize_timestamp(1591161115000000))


def test_too_large_raises():
    with pytest.raises(ValueError, match="too large"):
        normalize_timestamp(1e25)


def test_too_large_int_raises():
    with pytest.raises(ValueError):
        normalize_timestamp(10**30)


def test_string_raises_type_error():
    with pytest.raises(TypeError):
        normalize_timestamp("1591161115")


def test_none_raises_type_error():
    with pytest.raises(TypeError):
        normalize_timestamp(None)
