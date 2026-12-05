import pytest
from loans import calculate_late_payment_penalty


def test_default_penalty_rate():
    assert calculate_late_payment_penalty(5000, 10) == pytest.approx(1000.0)


def test_custom_penalty_rate():
    assert calculate_late_payment_penalty(5000, 10, penalty_rate=0.01) == pytest.approx(500.0)


def test_one_day_late():
    assert calculate_late_payment_penalty(1000, 1) == pytest.approx(20.0)


def test_zero_days_late():
    assert calculate_late_payment_penalty(5000, 0) == 0.0


def test_zero_penalty_rate():
    assert calculate_late_payment_penalty(5000, 30, penalty_rate=0) == 0.0


def test_rounding():
    assert calculate_late_payment_penalty(333.33, 1) == pytest.approx(6.67)


def test_fractional_days():
    assert calculate_late_payment_penalty(1000, 0.5) == pytest.approx(10.0)


def test_zero_emi_returns_none():
    assert calculate_late_payment_penalty(0, 5) is None


def test_negative_emi_returns_none():
    assert calculate_late_payment_penalty(-100, 5) is None


def test_negative_days_returns_none():
    assert calculate_late_payment_penalty(1000, -1) is None


def test_none_emi_raises():
    with pytest.raises(TypeError):
        calculate_late_payment_penalty(None, 5)


def test_none_days_raises():
    with pytest.raises(TypeError):
        calculate_late_payment_penalty(1000, None)
