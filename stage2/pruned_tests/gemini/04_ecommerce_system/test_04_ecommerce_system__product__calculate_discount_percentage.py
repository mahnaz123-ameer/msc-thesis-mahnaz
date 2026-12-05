import pytest

from product import calculate_discount_percentage


def test_standard_integer_discount():
    assert calculate_discount_percentage(100, 80) == 20.0


def test_standard_float_discount():
    assert calculate_discount_percentage(19.99, 14.99) == 25.01


def test_repeating_decimal_rounding():
    assert calculate_discount_percentage(300, 200) == 33.33
    assert calculate_discount_percentage(600, 200) == 66.67


def test_small_percentage_discount():
    assert calculate_discount_percentage(1000, 999) == 0.1


def test_no_discount_equal_prices():
    assert calculate_discount_percentage(100, 100) == 0.0


def test_full_discount_zero_current_price():
    assert calculate_discount_percentage(100, 0) == 100.0


def test_current_price_greater_than_original_price():
    assert calculate_discount_percentage(100, 120) == 0


def test_zero_original_price_returns_none():
    assert calculate_discount_percentage(0, 50) is None


def test_both_prices_zero_returns_none():
    assert calculate_discount_percentage(0, 0) is None


def test_negative_original_price_returns_none():
    assert calculate_discount_percentage(-100, 50) is None
    assert calculate_discount_percentage(-100, -50) is None


def test_negative_current_price_with_positive_original():
    assert calculate_discount_percentage(100, -20) == 120.0


def test_very_small_positive_prices():
    assert calculate_discount_percentage(0.01, 0.005) == 50.0


def test_very_large_prices():
    assert calculate_discount_percentage(1_000_000_000, 500_000_000) == 50.0


def test_none_original_price_raises_type_error():
    with pytest.raises(TypeError):
        calculate_discount_percentage(None, 50)


def test_none_current_price_with_positive_original_raises_type_error():
    with pytest.raises(TypeError):
        calculate_discount_percentage(100, None)


def test_none_current_price_with_non_positive_original_returns_none():
    assert calculate_discount_percentage(0, None) is None


def test_string_inputs_raise_type_error():
    with pytest.raises(TypeError):
        calculate_discount_percentage("100", 80)
    with pytest.raises(TypeError):
        calculate_discount_percentage(100, "80")


def test_non_numeric_collection_inputs_raise_type_error():
    with pytest.raises(TypeError):
        calculate_discount_percentage([100], 80)
    with pytest.raises(TypeError):
        calculate_discount_percentage(100, {"price": 80})
