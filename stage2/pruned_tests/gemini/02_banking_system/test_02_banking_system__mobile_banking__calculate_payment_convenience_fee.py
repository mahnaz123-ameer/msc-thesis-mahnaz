import pytest
from mobile_banking import calculate_payment_convenience_fee


def test_calculate_payment_convenience_fee_default_percent():
    # Normal case with default percent (1.0%)
    amount = 100.0
    expected = 1.00
    assert calculate_payment_convenience_fee(amount) == expected


def test_calculate_payment_convenience_fee_custom_percent():
    # Normal case with a custom percent
    amount = 200.0
    percent = 2.5
    expected = 5.00
    assert calculate_payment_convenience_fee(amount, percent) == expected


def test_calculate_payment_convenience_fee_rounding():
    # Case requiring rounding to 2 decimal places
    amount = 123.45
    percent = 1.5
    # 123.45 * 0.015 = 1.85175 -> rounds to 1.85
    expected = 1.85
    assert calculate_payment_convenience_fee(amount, percent) == expected


def test_calculate_payment_convenience_fee_zero_percent():
    # Edge case with 0% fee
    amount = 500.0
    percent = 0.0
    expected = 0.00
    assert calculate_payment_convenience_fee(amount, percent) == expected


def test_calculate_payment_convenience_fee_zero_amount():
    # Invalid input: amount is zero
    assert calculate_payment_convenience_fee(0) is None


def test_calculate_payment_convenience_fee_negative_amount():
    # Invalid input: amount is negative
    assert calculate_payment_convenience_fee(-50.0) is None
