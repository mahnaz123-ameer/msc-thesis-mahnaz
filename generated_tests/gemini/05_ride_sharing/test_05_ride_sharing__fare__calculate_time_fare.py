import pytest
from fare import calculate_time_fare


def test_calculate_time_fare_normal_cases():
    # bike: 10 mins * 1.5 = 15.0
    assert calculate_time_fare(10, "bike") == 15.0
    # cng: 15 mins * 2 = 30.0
    assert calculate_time_fare(15, "cng") == 30.0
    # auto: 20 mins * 1.8 = 36.0
    assert calculate_time_fare(20, "auto") == 36.0
    # car: 5 mins * 3 = 15.0
    assert calculate_time_fare(5, "car") == 15.0
    # premium: 12 mins * 5 = 60.0
    assert calculate_time_fare(12, "premium") == 60.0


def test_calculate_time_fare_unknown_ride_type():
    # Unknown ride types should default to a rate of 2 per min
    assert calculate_time_fare(10, "spaceship") == 20.0
    assert calculate_time_fare(10, "") == 20.0
    assert calculate_time_fare(10, None) == 20.0


def test_calculate_time_fare_edge_cases():
    # Zero duration
    assert calculate_time_fare(0, "car") == 0.0
    # Floating point duration
    assert calculate_time_fare(3.33, "bike") == 5.0  # 3.33 * 1.5 = 4.995 -> rounds to 5.0


def test_calculate_time_fare_invalid_inputs():
    # Negative duration should return None
    assert calculate_time_fare(-1, "car") is None
    assert calculate_time_fare(-0.5, "bike") is None
