import pytest
from interest import calculate_tax_on_interest


def test_default_rate():
    assert calculate_tax_on_interest(1000) == pytest.approx(100.0)


def test_custom_rate():
    assert calculate_tax_on_interest(1000, 20) == pytest.approx(200.0)


def test_rounding():
    assert calculate_tax_on_interest(123.456, 10) == pytest.approx(12.35)


def test_zero_interest():
    assert calculate_tax_on_interest(0) == 0.0


def test_zero_tax_rate():
    assert calculate_tax_on_interest(5000, 0) == 0.0


def test_full_tax_rate():
    assert calculate_tax_on_interest(500, 100) == pytest.approx(500.0)


def test_rate_above_100_allowed():
    assert calculate_tax_on_interest(100, 150) == pytest.approx(150.0)


def test_negative_interest_returns_none():
    assert calculate_tax_on_interest(-1) is None


def test_negative_rate_returns_none():
    assert calculate_tax_on_interest(1000, -5) is None


def test_none_interest_raises():
    with pytest.raises(TypeError):
        calculate_tax_on_interest(None)


def test_string_interest_raises():
    with pytest.raises(TypeError):
        calculate_tax_on_interest("1000")
