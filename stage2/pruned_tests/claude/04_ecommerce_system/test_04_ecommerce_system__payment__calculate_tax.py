import pytest
from payment import calculate_tax


def test_default_rate_five_percent():
    assert calculate_tax(1000) == 50.0


def test_custom_rate():
    assert calculate_tax(1000, tax_rate=15) == 150.0


def test_rounding():
    assert calculate_tax(99.99) == 5.0
    assert calculate_tax(123.45, tax_rate=7.5) == 9.26


def test_zero_subtotal():
    assert calculate_tax(0) == 0


def test_zero_rate():
    assert calculate_tax(500, tax_rate=0) == 0


def test_negative_subtotal_returns_none():
    assert calculate_tax(-1) is None


def test_negative_rate_returns_none():
    assert calculate_tax(100, tax_rate=-5) is None


def test_hundred_percent_rate():
    assert calculate_tax(250, tax_rate=100) == 250.0


def test_non_numeric_subtotal_raises():
    with pytest.raises(TypeError):
        calculate_tax("100")


def test_none_rate_raises():
    with pytest.raises(TypeError):
        calculate_tax(100, tax_rate=None)
