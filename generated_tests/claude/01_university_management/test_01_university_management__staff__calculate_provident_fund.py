import pytest
from staff import calculate_provident_fund


def test_default_percent():
    assert calculate_provident_fund(50000) == 5000.0


def test_custom_percent():
    assert calculate_provident_fund(50000, pf_percent=12) == 6000.0


def test_zero_percent():
    assert calculate_provident_fund(50000, pf_percent=0) == 0


def test_hundred_percent():
    assert calculate_provident_fund(1000, pf_percent=100) == 1000.0


def test_rounding_to_two_decimals():
    assert calculate_provident_fund(1234.567) == 123.46


def test_fractional_percent():
    assert calculate_provident_fund(10000, pf_percent=7.5) == 750.0


def test_small_salary():
    assert calculate_provident_fund(1) == 0.1


def test_zero_salary_returns_none():
    assert calculate_provident_fund(0) is None


def test_negative_salary_returns_none():
    assert calculate_provident_fund(-100) is None


def test_none_salary_raises():
    with pytest.raises(TypeError):
        calculate_provident_fund(None)


def test_string_salary_raises():
    with pytest.raises(TypeError):
        calculate_provident_fund("50000")
