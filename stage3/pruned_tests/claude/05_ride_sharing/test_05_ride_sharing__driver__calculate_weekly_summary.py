import pytest
from driver import calculate_weekly_summary


def test_normal_summary():
    assert calculate_weekly_summary(10, 250.0) == {"rides": 10, "earnings": 250.0, "avg_per_ride": 25.0}


def test_average_rounded_to_two_decimals():
    result = calculate_weekly_summary(3, 100)
    assert result["avg_per_ride"] == 33.33


def test_zero_rides_avg_zero():
    assert calculate_weekly_summary(0, 0) == {"rides": 0, "earnings": 0, "avg_per_ride": 0}


def test_zero_rides_with_earnings():
    result = calculate_weekly_summary(0, 50)
    assert result["avg_per_ride"] == 0
    assert result["earnings"] == 50


def test_rides_with_zero_earnings():
    assert calculate_weekly_summary(5, 0)["avg_per_ride"] == 0


def test_negative_rides_returns_none():
    assert calculate_weekly_summary(-1, 100) is None


def test_negative_earnings_returns_none():
    assert calculate_weekly_summary(5, -0.01) is None


def test_both_negative_returns_none():
    assert calculate_weekly_summary(-3, -3) is None


def test_single_ride():
    assert calculate_weekly_summary(1, 17.456)["avg_per_ride"] == 17.46


def test_large_values():
    result = calculate_weekly_summary(1000, 123456.78)
    assert result["avg_per_ride"] == 123.46


def test_keys_present():
    assert set(calculate_weekly_summary(2, 10)) == {"rides", "earnings", "avg_per_ride"}


def test_none_rides_raises():
    with pytest.raises(TypeError):
        calculate_weekly_summary(None, 10)


def test_string_earnings_raises():
    with pytest.raises(TypeError):
        calculate_weekly_summary(5, "100")
