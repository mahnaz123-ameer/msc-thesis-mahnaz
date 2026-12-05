import pytest
from driver import calculate_weekly_summary


def test_calculate_weekly_summary_normal():
    res = calculate_weekly_summary(10, 2500)
    assert res == {"rides": 10, "earnings": 2500, "avg_per_ride": 250.0}


def test_calculate_weekly_summary_rounding():
    res = calculate_weekly_summary(3, 100)
    assert res == {"rides": 3, "earnings": 100, "avg_per_ride": 33.33}


def test_calculate_weekly_summary_zero_rides():
    assert calculate_weekly_summary(0, 0) == {"rides": 0, "earnings": 0, "avg_per_ride": 0}
    assert calculate_weekly_summary(0, 50) == {"rides": 0, "earnings": 50, "avg_per_ride": 0}


def test_calculate_weekly_summary_zero_earnings():
    assert calculate_weekly_summary(5, 0) == {"rides": 5, "earnings": 0, "avg_per_ride": 0.0}


def test_calculate_weekly_summary_negative_inputs():
    assert calculate_weekly_summary(-1, 100) is None
    assert calculate_weekly_summary(5, -10) is None
    assert calculate_weekly_summary(-2, -20) is None


def test_calculate_weekly_summary_invalid_type_raises():
    with pytest.raises(TypeError):
        calculate_weekly_summary(None, 100)
