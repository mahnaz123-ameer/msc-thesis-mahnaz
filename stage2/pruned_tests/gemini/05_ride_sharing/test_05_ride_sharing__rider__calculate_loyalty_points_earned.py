import pytest
from rider import calculate_loyalty_points_earned


def test_calculate_loyalty_points_normal_fare():
    # 55 -> 55 / 10 = 5.5 -> int(5.5) = 5
    assert calculate_loyalty_points_earned(55) == 5


def test_calculate_loyalty_points_exact_multiple():
    # 100 -> 100 / 10 = 10.0 -> int(10.0) = 10
    assert calculate_loyalty_points_earned(100) == 10


def test_calculate_loyalty_points_small_fare():
    # 5 -> 5 / 10 = 0.5 -> int(0.5) = 0
    assert calculate_loyalty_points_earned(5) == 0


def test_calculate_loyalty_points_zero_fare():
    # Fare of 0 should return 0 points
    assert calculate_loyalty_points_earned(0) == 0


def test_calculate_loyalty_points_negative_fare():
    # Negative fares should return 0 points
    assert calculate_loyalty_points_earned(-15.5) == 0


def test_calculate_loyalty_points_large_fare():
    # 1250.75 -> 1250.75 / 10 = 125.075 -> int(125.075) = 125
    assert calculate_loyalty_points_earned(1250.75) == 125
