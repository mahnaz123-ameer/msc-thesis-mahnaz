import pytest
from fees import calculate_tuition_fee


def test_calculate_tuition_fee_normal():
    # Standard positive credit hours with default fee per credit (5000)
    assert calculate_tuition_fee(3) == 15000
    assert calculate_tuition_fee(12) == 60000


def test_calculate_tuition_fee_custom_rate():
    # Positive credit hours with a custom fee per credit
    assert calculate_tuition_fee(4, fee_per_credit=1000) == 4000
    assert calculate_tuition_fee(6, fee_per_credit=7500) == 45000


def test_calculate_tuition_fee_zero_credits():
    # Edge case: zero credit hours
    assert calculate_tuition_fee(0) == 0
    assert calculate_tuition_fee(0, fee_per_credit=5000) == 0


def test_calculate_tuition_fee_negative_credits():
    # Edge case: negative credit hours should return None
    assert calculate_tuition_fee(-1) is None
    assert calculate_tuition_fee(-15, fee_per_credit=5000) is None


def test_calculate_tuition_fee_zero_and_negative_fee():
    # Edge cases with zero or negative fee per credit
    assert calculate_tuition_fee(5, fee_per_credit=0) == 0
    assert calculate_tuition_fee(5, fee_per_credit=-500) == -2500
