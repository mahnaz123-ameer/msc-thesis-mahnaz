import pytest
from interest import calculate_real_interest_rate


def test_positive_real_rate():
    assert calculate_real_interest_rate(10, 5) == pytest.approx(4.7619, abs=1e-4)


def test_equal_rates_give_zero():
    assert calculate_real_interest_rate(6, 6) == pytest.approx(0.0)


def test_negative_real_rate():
    assert calculate_real_interest_rate(5, 10) == pytest.approx(-4.5455, abs=1e-4)


def test_zero_inflation_returns_nominal():
    assert calculate_real_interest_rate(8, 0) == pytest.approx(8.0)


def test_zero_nominal():
    # (1 / 1.02 - 1) * 100 = -1.9608
    assert calculate_real_interest_rate(0, 2) == pytest.approx(-1.9608, abs=1e-4)


def test_deflation_increases_real_rate():
    assert calculate_real_interest_rate(5, -2) > 5


def test_result_rounded_to_four_decimals():
    result = calculate_real_interest_rate(7.3, 3.1)
    assert result == round(result, 4)


def test_none_nominal_returns_none():
    assert calculate_real_interest_rate(None, 5) is None


def test_none_inflation_returns_none():
    assert calculate_real_interest_rate(5, None) is None


def test_both_none_returns_none():
    assert calculate_real_interest_rate(None, None) is None


def test_inflation_minus_100_raises_zero_division():
    with pytest.raises(ZeroDivisionError):
        calculate_real_interest_rate(5, -100)


def test_string_input_raises():
    with pytest.raises(TypeError):
        calculate_real_interest_rate("5", 2)
