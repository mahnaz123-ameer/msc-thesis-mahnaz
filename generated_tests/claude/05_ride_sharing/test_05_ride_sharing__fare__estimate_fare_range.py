import pytest
from fare import estimate_fare_range


def test_returns_min_max_dict():
    result = estimate_fare_range("standard", 10)
    assert set(result) == {"min", "max"}


def test_max_greater_than_min():
    result = estimate_fare_range("standard", 10)
    assert result["max"] > result["min"]


def test_min_positive():
    assert estimate_fare_range("standard", 5)["min"] > 0


def test_longer_distance_higher_range():
    short = estimate_fare_range("standard", 2)
    long = estimate_fare_range("standard", 20)
    assert long["min"] > short["min"]
    assert long["max"] > short["max"]


def test_zero_distance_min_equals_max():
    result = estimate_fare_range("standard", 0)
    assert result is not None
    assert result["min"] == result["max"]


def test_values_rounded():
    result = estimate_fare_range("standard", 7.7)
    assert round(result["min"], 2) == result["min"]
    assert round(result["max"], 2) == result["max"]


def test_premium_more_than_standard():
    assert estimate_fare_range("premium", 10)["min"] > estimate_fare_range("standard", 10)["min"]


def test_negative_distance_returns_none():
    assert estimate_fare_range("standard", -5) is None


def test_invalid_ride_type():
    try:
        result = estimate_fare_range("spaceship", 10)
    except (TypeError, KeyError, ValueError):
        return
    assert result is None
