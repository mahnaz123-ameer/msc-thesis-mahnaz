import pytest
from loans import calculate_simple_interest


def test_basic_simple_interest():
    assert calculate_simple_interest(10000, 5, 2) == pytest.approx(1000.0)


def test_one_year():
    assert calculate_simple_interest(2500, 8, 1) == pytest.approx(200.0)


def test_fractional_years():
    assert calculate_simple_interest(1000, 10, 0.5) == pytest.approx(50.0)


def test_fractional_rate():
    assert calculate_simple_interest(1000, 7.5, 1) == pytest.approx(75.0)


def test_rounding():
    assert calculate_simple_interest(333.33, 3, 1) == pytest.approx(10.0)


def test_linear_in_years():
    assert calculate_simple_interest(1000, 5, 4) == pytest.approx(2 * calculate_simple_interest(1000, 5, 2))


def test_tiny_values():
    assert calculate_simple_interest(0.01, 0.01, 0.01) == 0.0


def test_zero_principal_returns_none():
    assert calculate_simple_interest(0, 5, 1) is None


def test_negative_principal_returns_none():
    assert calculate_simple_interest(-1000, 5, 1) is None


def test_zero_rate_returns_none():
    assert calculate_simple_interest(1000, 0, 1) is None


def test_negative_rate_returns_none():
    assert calculate_simple_interest(1000, -5, 1) is None


def test_zero_years_returns_none():
    assert calculate_simple_interest(1000, 5, 0) is None


def test_negative_years_returns_none():
    assert calculate_simple_interest(1000, 5, -1) is None


def test_none_input_raises():
    with pytest.raises(TypeError):
        calculate_simple_interest(None, 5, 1)


def test_string_input_raises():
    with pytest.raises(TypeError):
        calculate_simple_interest(1000, "5", 1)
