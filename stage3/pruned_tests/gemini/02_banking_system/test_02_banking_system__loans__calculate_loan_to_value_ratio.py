import pytest
from loans import calculate_loan_to_value_ratio




def test_calculate_loan_to_value_ratio_decimal_rounding():
    # 33,333 / 100,000 = 33.333%, should round to 33.33
    assert calculate_loan_to_value_ratio(33333, 100000) == 33.33








def test_calculate_loan_to_value_ratio_zero_asset():
    # Asset value of zero should return None to avoid division by zero
    assert calculate_loan_to_value_ratio(50000, 0) is None


def test_calculate_loan_to_value_ratio_negative_asset():
    # Negative asset value should return None
    assert calculate_loan_to_value_ratio(50000, -100000) is None


def test_calculate_loan_to_value_ratio_negative_loan():
    # Negative loan amount should be handled correctly (negative LTV percentage)
    assert calculate_loan_to_value_ratio(-10000, 100000) == -10.0
