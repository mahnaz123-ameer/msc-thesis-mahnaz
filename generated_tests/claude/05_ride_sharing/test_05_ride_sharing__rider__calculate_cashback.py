import pytest
from rider import calculate_cashback


def test_basic_cashback():
    assert calculate_cashback(200, 10) == 20.0


def test_cashback_capped_at_default_max():
    assert calculate_cashback(1000, 10) == 50


def test_cashback_equal_to_max():
    assert calculate_cashback(500, 10) == 50


def test_custom_max_cashback():
    assert calculate_cashback(1000, 10, max_cashback=80) == 80


def test_custom_max_not_reached():
    assert calculate_cashback(100, 5, max_cashback=80) == 5.0


def test_rounding_two_decimals():
    assert calculate_cashback(33.33, 3) == 1.0


def test_rounding_fractional():
    assert calculate_cashback(123.45, 7) == 8.64


def test_zero_fare_returns_zero():
    assert calculate_cashback(0, 10) == 0


def test_negative_fare_returns_zero():
    assert calculate_cashback(-100, 10) == 0


def test_zero_percent_returns_zero():
    assert calculate_cashback(100, 0) == 0


def test_negative_percent_returns_zero():
    assert calculate_cashback(100, -5) == 0


def test_hundred_percent_capped():
    assert calculate_cashback(30, 100) == 30.0
    assert calculate_cashback(60, 100) == 50


def test_zero_max_cashback():
    assert calculate_cashback(100, 10, max_cashback=0) == 0


def test_string_fare_raises():
    with pytest.raises(TypeError):
        calculate_cashback("100", 10)


def test_none_percent_raises():
    with pytest.raises(TypeError):
        calculate_cashback(100, None)
