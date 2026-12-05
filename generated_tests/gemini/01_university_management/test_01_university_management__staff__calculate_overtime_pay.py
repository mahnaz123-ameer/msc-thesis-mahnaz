import pytest
from staff import calculate_overtime_pay


def test_calculate_overtime_pay_normal():
    # Standard case with default multiplier (1.5)
    # 20.0 hourly rate, 5 hours overtime -> 20.0 * 5 * 1.5 = 150.0
    assert calculate_overtime_pay(20.0, 5) == 150.0


def test_calculate_overtime_pay_custom_multiplier():
    # Case with custom multiplier
    # 10.0 hourly rate, 10 hours overtime, 2.0 multiplier -> 10.0 * 10 * 2.0 = 200.0
    assert calculate_overtime_pay(10.0, 10, multiplier=2.0) == 200.0


def test_calculate_overtime_pay_rounding():
    # Case requiring rounding to 2 decimal places
    # 15.55 hourly rate, 3 hours overtime, 1.5 multiplier -> 15.55 * 3 * 1.5 = 69.975 -> rounds to 69.98
    assert calculate_overtime_pay(15.55, 3, multiplier=1.5) == 69.98


def test_calculate_overtime_pay_zero_hours():
    # Zero overtime hours should result in 0.0 pay
    assert calculate_overtime_pay(25.0, 0) == 0.0


def test_calculate_overtime_pay_zero_hourly_rate():
    # Hourly rate of 0 is invalid
    assert calculate_overtime_pay(0.0, 5) is None


def test_calculate_overtime_pay_negative_hourly_rate():
    # Negative hourly rate is invalid
    assert calculate_overtime_pay(-15.0, 5) is None


def test_calculate_overtime_pay_negative_hours():
    # Negative overtime hours is invalid
    assert calculate_overtime_pay(20.0, -2) is None


def test_calculate_overtime_pay_both_invalid():
    # Both hourly rate and overtime hours invalid
    assert calculate_overtime_pay(-10.0, -5) is None
