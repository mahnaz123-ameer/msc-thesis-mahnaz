import pytest
from loans import calculate_total_repayment


def test_basic_total():
    assert calculate_total_repayment(1000, 12) == pytest.approx(12000.0)


def test_float_emi():
    assert calculate_total_repayment(8884.88, 12) == pytest.approx(106618.56)


def test_single_month():
    assert calculate_total_repayment(5000, 1) == pytest.approx(5000.0)


def test_rounding_two_decimals():
    result = calculate_total_repayment(333.333, 3)
    assert result == pytest.approx(1000.0)
    assert result == round(result, 2)


def test_long_tenure():
    assert calculate_total_repayment(2500.5, 240) == pytest.approx(600120.0)


def test_zero_emi_returns_none():
    assert calculate_total_repayment(0, 12) is None


def test_negative_emi_returns_none():
    assert calculate_total_repayment(-100, 12) is None


def test_zero_tenure_returns_none():
    assert calculate_total_repayment(1000, 0) is None


def test_negative_tenure_returns_none():
    assert calculate_total_repayment(1000, -12) is None


def test_none_emi_raises():
    with pytest.raises(TypeError):
        calculate_total_repayment(None, 12)


def test_string_tenure_raises():
    with pytest.raises(TypeError):
        calculate_total_repayment(1000, "12")
