import pytest
from safety import is_ride_duration_suspicious


def test_normal_ride_not_suspicious():
    assert is_ride_duration_suspicious(30, 10) is False


def test_fast_ride_suspicious():
    assert is_ride_duration_suspicious(5, 20) is True


def test_exactly_max_speed_not_suspicious():
    assert is_ride_duration_suspicious(60, 80) is False


def test_just_over_max_speed():
    assert is_ride_duration_suspicious(60, 80.1) is True


def test_custom_max_speed():
    assert is_ride_duration_suspicious(60, 50, max_speed_kmh=40) is True
    assert is_ride_duration_suspicious(60, 50, max_speed_kmh=60) is False


def test_zero_duration_false():
    assert is_ride_duration_suspicious(0, 10) is False


def test_negative_duration_false():
    assert is_ride_duration_suspicious(-5, 10) is False


def test_zero_distance_false():
    assert is_ride_duration_suspicious(10, 0) is False


def test_negative_distance_false():
    assert is_ride_duration_suspicious(10, -3) is False


def test_float_inputs():
    assert is_ride_duration_suspicious(0.5, 1) is True


def test_string_duration_raises():
    with pytest.raises(TypeError):
        is_ride_duration_suspicious("10", 5)


def test_none_distance_raises():
    with pytest.raises(TypeError):
        is_ride_duration_suspicious(10, None)
