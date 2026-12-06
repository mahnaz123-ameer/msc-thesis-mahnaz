import pytest
from staff import calculate_annual_bonus


def test_default_one_month():
    assert calculate_annual_bonus(30000) == 30000


def test_two_months():
    assert calculate_annual_bonus(30000, 2) == 60000


def test_fractional_months():
    assert calculate_annual_bonus(10000, 0.5) == 5000


def test_float_salary():
    assert calculate_annual_bonus(1234.5, 2) == pytest.approx(2469.0)


def test_large_values():
    assert calculate_annual_bonus(10**9, 12) == 12 * 10**9


def test_zero_salary_returns_none():
    assert calculate_annual_bonus(0) is None


def test_negative_salary_returns_none():
    assert calculate_annual_bonus(-500, 2) is None


def test_zero_months_returns_none():
    assert calculate_annual_bonus(30000, 0) is None


def test_negative_months_returns_none():
    assert calculate_annual_bonus(30000, -1) is None


def test_both_invalid_returns_none():
    assert calculate_annual_bonus(-1, -1) is None


def test_small_positive_values():
    assert calculate_annual_bonus(0.01, 0.01) == pytest.approx(0.0001)


def test_none_salary_raises():
    with pytest.raises(TypeError):
        calculate_annual_bonus(None)


def test_string_salary_raises():
    with pytest.raises(TypeError):
        calculate_annual_bonus("1000")


def test_none_months_raises():
    with pytest.raises(TypeError):
        calculate_annual_bonus(1000, None)
