import pytest
from interest import calculate_break_even_months


def test_normal_case():
    # interest = 100, fee = 50 -> 50 / 50 = 1.0
    assert calculate_break_even_months(10000, 50, 1) == 1.0


def test_result_rounded_to_one_decimal():
    # interest = 1000, fee = 100 -> 100 / 900 = 0.111...
    assert calculate_break_even_months(100000, 100, 1) == 0.1


def test_larger_ratio():
    # interest = 100, fee = 80 -> 80 / 20 = 4.0
    assert calculate_break_even_months(10000, 80, 1) == 4.0


def test_zero_fee_returns_zero():
    assert calculate_break_even_months(10000, 0, 1) == 0.0


def test_fractional_rate():
    # interest = 50000 * 0.005 = 250, fee = 50 -> 50 / 200 = 0.25 -> 0.2 or 0.3 depending on rounding
    assert calculate_break_even_months(50000, 50, 0.5) == pytest.approx(0.25, abs=0.05)


def test_interest_equal_to_fee_returns_none():
    assert calculate_break_even_months(10000, 100, 1) is None


def test_interest_below_fee_returns_none():
    assert calculate_break_even_months(10000, 200, 1) is None


def test_zero_principal_returns_none():
    assert calculate_break_even_months(0, 10, 1) is None


def test_negative_principal_returns_none():
    assert calculate_break_even_months(-1000, 10, 1) is None


def test_negative_fee_returns_none():
    assert calculate_break_even_months(10000, -1, 1) is None


def test_zero_rate_returns_none():
    assert calculate_break_even_months(10000, 10, 0) is None


def test_negative_rate_returns_none():
    assert calculate_break_even_months(10000, 10, -1) is None


def test_none_principal_raises():
    with pytest.raises(TypeError):
        calculate_break_even_months(None, 10, 1)


def test_string_rate_raises():
    with pytest.raises(TypeError):
        calculate_break_even_months(10000, 10, "1")
