import pytest
from loans import calculate_loan_to_value_ratio


def test_calculate_loan_to_value_ratio_normal():
    # 50,000 loan on 100,000 asset should be 50.0%
    assert calculate_loan_to_value_ratio(50000, 100000) == 50.0


def test_calculate_loan_to_value_ratio_decimal_rounding():
    # 33,333 / 100,000 = 33.333%, should round to 33.33
    assert calculate_loan_to_value_ratio(33333, 100000) == 33.33


def test_calculate_loan_to_value_ratio_zero_loan():
    # Zero loan amount should yield 0.0%
    assert calculate_loan_to_value_ratio(0, 100000) == 0.0


def test_calculate_loan_to_value_ratio_full_ltv():
    # 100% LTV
    assert calculate_loan_to_value_ratio(150000, 150000) == 100.0


def test_calculate_loan_to_value_ratio_high_ltv():
    # Loan greater than asset value
    assert calculate_loan_to_value_ratio(120000, 100000) == 120.0


def test_calculate_loan_to_value_ratio_zero_asset():
    # Asset value of zero should return None to avoid division by zero
    assert calculate_loan_to_value_ratio(50000, 0) is None


def test_calculate_loan_to_value_ratio_negative_asset():
    # Negative asset value should return None
    assert calculate_loan_to_value_ratio(50000, -100000) is None


def test_calculate_loan_to_value_ratio_negative_loan():
    # Negative loan amount should be handled correctly (negative LTV percentage)
    assert calculate_loan_to_value_ratio(-10000, 100000) == -10.0
