import pytest
from library import calculate_fine


def test_calculate_fine_normal():
    # 3 days overdue, default fine (10 per day) = 30
    assert calculate_fine(3) == 30

    # 5 days overdue, custom fine (15 per day) = 75
    assert calculate_fine(5, fine_per_day=15) == 75


def test_calculate_fine_zero_days():
    # 0 days overdue should result in 0 fine
    assert calculate_fine(0) == 0
    assert calculate_fine(0, fine_per_day=20, max_fine=100) == 0


def test_calculate_fine_cap_at_max():
    # 10 days overdue, 10 per day = 100, capped at max_fine (50)
    assert calculate_fine(10, fine_per_day=10, max_fine=50) == 50

    # Exactly hitting the max fine limit (5 days * 10 = 50, max 50)
    assert calculate_fine(5, fine_per_day=10, max_fine=50) == 50


def test_calculate_fine_custom_max():
    # 50 days overdue, 10 per day = 500, but max_fine is 200
    assert calculate_fine(50, fine_per_day=10, max_fine=200) == 200


def test_calculate_fine_invalid_negative_days():
    # Negative days overdue should return None
    assert calculate_fine(-1) is None
    assert calculate_fine(-10, fine_per_day=10, max_fine=500) is None


def test_calculate_fine_edge_zero_rates():
    # Zero fine per day
    assert calculate_fine(10, fine_per_day=0) == 0

    # Zero max fine
    assert calculate_fine(5, fine_per_day=10, max_fine=0) == 0
