import pytest
from promotions import calculate_bundle_discount


def test_basic_bundle():
    assert calculate_bundle_discount([100, 200, 300], 10) == 540.0


def test_single_item():
    assert calculate_bundle_discount([1000], 25) == 750.0


def test_rounding():
    assert calculate_bundle_discount([33.33, 33.33], 15) == 56.66


def test_hundred_percent():
    assert calculate_bundle_discount([100, 50], 100) == 0


def test_tuple_input():
    assert calculate_bundle_discount((50, 50), 50) == 50.0


def test_empty_list_returns_none():
    assert calculate_bundle_discount([], 10) is None


def test_none_items_returns_none():
    assert calculate_bundle_discount(None, 10) is None


def test_zero_discount_returns_none():
    assert calculate_bundle_discount([100], 0) is None


def test_negative_discount_returns_none():
    assert calculate_bundle_discount([100], -5) is None


def test_non_numeric_prices_raise():
    with pytest.raises(TypeError):
        calculate_bundle_discount(["100", "200"], 10)


def test_non_numeric_discount_raises():
    with pytest.raises(TypeError):
        calculate_bundle_discount([100], "10")
