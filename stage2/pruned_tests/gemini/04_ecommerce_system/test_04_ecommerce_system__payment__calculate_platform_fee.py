import pytest
from payment import calculate_platform_fee


def test_calculate_platform_fee_default_percent():
    # 1.5% of 100.00 is 1.50
    assert calculate_platform_fee(100.00) == 1.50


def test_calculate_platform_fee_custom_percent():
    # 5.0% of 200.00 is 10.00
    assert calculate_platform_fee(200.00, fee_percent=5.0) == 10.00


def test_calculate_platform_fee_zero_subtotal():
    assert calculate_platform_fee(0.00) == 0.00


def test_calculate_platform_fee_rounding():
    # 1.5% of 33.33 = 0.49995, rounded to 2 decimal places should be 0.50
    assert calculate_platform_fee(33.33) == 0.50


def test_calculate_platform_fee_negative_subtotal():
    assert calculate_platform_fee(-10.00) is None


def test_calculate_platform_fee_zero_percent():
    assert calculate_platform_fee(100.00, fee_percent=0.0) == 0.00
