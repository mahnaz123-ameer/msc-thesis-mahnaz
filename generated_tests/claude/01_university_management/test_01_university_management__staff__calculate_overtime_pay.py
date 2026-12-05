import pytest
from staff import calculate_overtime_pay


def test_default_multiplier():
    assert calculate_overtime_pay(100, 10) == 1500.0


def test_custom_multiplier():
    assert calculate_overtime_pay(100, 10, 2) == 2000


def test_multiplier_one():
    assert calculate_overtime_pay(50, 4, 1) == 200


def test_zero_hours():
    assert calculate_overtime_pay(100, 0) == 0


def test_fractional_hours():
    assert calculate_overtime_pay(100, 2.5) == 375.0


def test_rounding():
    assert calculate_overtime_pay(10.333, 3) == round(10.333 * 3 * 1.5, 2)


def test_zero_multiplier():
    assert calculate_overtime_pay(100, 5, 0) == 0


def test_zero_rate_returns_none():
    assert calculate_overtime_pay(0, 5) is None


def test_negative_rate_returns_none():
    assert calculate_overtime_pay(-10, 5) is None


def test_negative_hours_returns_none():
    assert calculate_overtime_pay(100, -1) is None


def test_negative_multiplier_not_validated():
    assert calculate_overtime_pay(100, 2, -1) == -200


def test_none_rate_raises():
    with pytest.raises(TypeError):
        calculate_overtime_pay(None, 5)


def test_string_hours_raises():
    with pytest.raises(TypeError):
        calculate_overtime_pay(100, "5")
