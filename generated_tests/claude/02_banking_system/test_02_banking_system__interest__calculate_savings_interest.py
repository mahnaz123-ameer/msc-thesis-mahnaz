import pytest
from interest import calculate_savings_interest


def test_six_months():
    assert calculate_savings_interest(10000, 12, 6) == pytest.approx(600.0)


def test_one_month():
    assert calculate_savings_interest(12000, 6, 1) == pytest.approx(60.0)


def test_full_year():
    assert calculate_savings_interest(5000, 4, 12) == pytest.approx(200.0)


def test_rounding_two_decimals():
    # 1000 * 0.05/12 * 1 = 4.1666...
    assert calculate_savings_interest(1000, 5, 1) == pytest.approx(4.17)


def test_small_balance():
    assert calculate_savings_interest(0.01, 1, 1) == 0.0


def test_fractional_months():
    assert calculate_savings_interest(12000, 12, 0.5) == pytest.approx(60.0)


def test_zero_balance_returns_none():
    assert calculate_savings_interest(0, 5, 12) is None


def test_negative_balance_returns_none():
    assert calculate_savings_interest(-100, 5, 12) is None


def test_zero_rate_returns_none():
    assert calculate_savings_interest(1000, 0, 12) is None


def test_negative_rate_returns_none():
    assert calculate_savings_interest(1000, -2, 12) is None


def test_zero_months_returns_none():
    assert calculate_savings_interest(1000, 5, 0) is None


def test_negative_months_returns_none():
    assert calculate_savings_interest(1000, 5, -1) is None


def test_none_balance_raises():
    with pytest.raises(TypeError):
        calculate_savings_interest(None, 5, 12)
