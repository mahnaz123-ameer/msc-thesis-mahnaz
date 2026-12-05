import pytest
from fare import calculate_total_fare


def test_returns_positive_number():
    total = calculate_total_fare("standard", 10, 20)
    assert isinstance(total, float) or isinstance(total, int)
    assert total > 0


def test_rounded_to_two_decimals():
    total = calculate_total_fare("standard", 7.3, 13)
    assert round(total, 2) == total


def test_longer_distance_costs_more():
    assert calculate_total_fare("standard", 20, 10) > calculate_total_fare("standard", 5, 10)


def test_longer_duration_costs_more():
    assert calculate_total_fare("standard", 10, 40) > calculate_total_fare("standard", 10, 5)


def test_surge_doubles_fare():
    normal = calculate_total_fare("standard", 10, 20, 1.0)
    surged = calculate_total_fare("standard", 10, 20, 2.0)
    assert surged == pytest.approx(normal * 2, abs=0.02)


def test_default_surge_is_one():
    assert calculate_total_fare("standard", 10, 20) == calculate_total_fare("standard", 10, 20, 1.0)


def test_zero_distance_and_duration_is_at_least_base():
    total = calculate_total_fare("standard", 0, 0)
    assert total is not None
    assert total > 0


def test_low_surge_floored_at_base():
    zero_trip = calculate_total_fare("standard", 0, 0)
    tiny_surge = calculate_total_fare("standard", 10, 20, 0.0)
    assert tiny_surge == zero_trip


def test_premium_more_expensive_than_standard():
    assert calculate_total_fare("premium", 10, 20) > calculate_total_fare("standard", 10, 20)


def test_negative_distance_returns_none():
    assert calculate_total_fare("standard", -5, 10) is None


def test_negative_duration_returns_none():
    assert calculate_total_fare("standard", 5, -10) is None


def test_invalid_ride_type():
    try:
        result = calculate_total_fare("spaceship", 10, 20)
    except (TypeError, KeyError, ValueError):
        return
    assert result is None
