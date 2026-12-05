import pytest
from product import calculate_discount_percentage


def test_basic_discount():
    assert calculate_discount_percentage(100, 75) == 25.0


def test_rounded_result():
    assert calculate_discount_percentage(3, 2) == 33.33


def test_no_discount():
    assert calculate_discount_percentage(100, 100) == 0


def test_full_discount():
    assert calculate_discount_percentage(100, 0) == 100.0


def test_price_increase_returns_zero():
    assert calculate_discount_percentage(100, 120) == 0


def test_zero_original_returns_none():
    assert calculate_discount_percentage(0, 10) is None


def test_negative_original_returns_none():
    assert calculate_discount_percentage(-50, 10) is None


def test_negative_current_price_over_100_percent():
    assert calculate_discount_percentage(100, -50) == 150.0


def test_float_prices():
    assert calculate_discount_percentage(199.99, 149.99) == 25.0


def test_non_numeric_raises():
    with pytest.raises(TypeError):
        calculate_discount_percentage("100", 50)
