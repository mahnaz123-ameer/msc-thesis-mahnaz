import pytest
from delivery import calculate_express_surcharge


def test_calculate_express_surcharge_default_percent():
    # Normal case with default surcharge percentage (50%)
    assert calculate_express_surcharge(100.0) == 50.0
    assert calculate_express_surcharge(45.50) == 22.75


def test_calculate_express_surcharge_custom_percent():
    # Normal case with custom surcharge percentage
    assert calculate_express_surcharge(200.0, surcharge_percent=25) == 50.0
    assert calculate_express_surcharge(100.0, surcharge_percent=0) == 0.0
    assert calculate_express_surcharge(100.0, surcharge_percent=100) == 100.0


def test_calculate_express_surcharge_rounding():
    # Edge case requiring rounding to 2 decimal places
    assert calculate_express_surcharge(33.33, surcharge_percent=50) == 16.66
    assert calculate_express_surcharge(10.0, surcharge_percent=33) == 3.3


def test_calculate_express_surcharge_zero_base():
    # Edge case: base charge is zero
    assert calculate_express_surcharge(0.0) == 0.0
    assert calculate_express_surcharge(0, surcharge_percent=50) == 0.0


def test_calculate_express_surcharge_negative_base():
    # Invalid input: negative base charge should return None
    assert calculate_express_surcharge(-1.0) is None
    assert calculate_express_surcharge(-100.50, surcharge_percent=20) is None
