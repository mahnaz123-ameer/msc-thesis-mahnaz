import pytest
from fare import calculate_base_fare


def test_calculate_base_fare_bike():
    assert calculate_base_fare("bike") == 25


def test_calculate_base_fare_cng():
    assert calculate_base_fare("cng") == 40


def test_calculate_base_fare_auto():
    assert calculate_base_fare("auto") == 35


def test_calculate_base_fare_car():
    assert calculate_base_fare("car") == 80


def test_calculate_base_fare_premium():
    assert calculate_base_fare("premium") == 150


def test_calculate_base_fare_unknown_ride_type():
    # Should fall back to default value of 40
    assert calculate_base_fare("spaceship") == 40
    assert calculate_base_fare("unknown") == 40
    assert calculate_base_fare("") == 40


def test_calculate_base_fare_invalid_types():
    # Test with non-string inputs, should return the default value 40 safely
    assert calculate_base_fare(None) == 40
    assert calculate_base_fare(123) == 40
    assert calculate_base_fare(["car"]) == 40
