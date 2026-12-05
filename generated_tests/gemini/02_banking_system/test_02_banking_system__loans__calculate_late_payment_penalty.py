import pytest
from loans import calculate_late_payment_penalty


def test_normal_case_default_rate():
    # EMI = 1000, 5 days late, default rate = 0.02
    # 1000 * 0.02 * 5 = 100.0
    result = calculate_late_payment_penalty(1000, 5)
    assert result == 100.0


def test_normal_case_custom_rate():
    # EMI = 5000, 10 days late, custom rate = 0.015
    # 5000 * 0.015 * 10 = 750.0
    result = calculate_late_payment_penalty(5000, 10, penalty_rate=0.015)
    assert result == 750.0


def test_zero_days_late():
    # 0 days late should result in 0 penalty
    result = calculate_late_payment_penalty(1000, 0)
    assert result == 0.0


def test_rounding_precision():
    # EMI = 333.33, 3 days late, default rate = 0.02
    # 333.33 * 0.02 * 3 = 19.9998 -> rounded to 20.0
    result = calculate_late_payment_penalty(333.33, 3)
    assert result == 20.0


def test_invalid_emi_zero():
    result = calculate_late_payment_penalty(0, 5)
    assert result is None


def test_invalid_emi_negative():
    result = calculate_late_payment_penalty(-500, 5)
    assert result is None


def test_invalid_days_late_negative():
    result = calculate_late_payment_penalty(1000, -1)
    assert result is None


def test_zero_penalty_rate():
    # Rate of 0 should result in 0 penalty
    result = calculate_late_payment_penalty(1000, 10, penalty_rate=0.0)
    assert result == 0.0
