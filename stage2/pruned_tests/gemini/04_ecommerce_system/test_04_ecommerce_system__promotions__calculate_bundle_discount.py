import pytest
from promotions import calculate_bundle_discount


def test_calculate_bundle_discount_normal():
    assert calculate_bundle_discount([10.0, 20.0, 30.0], 10) == 54.0


def test_calculate_bundle_discount_rounding():
    assert calculate_bundle_discount([10.33, 5.66], 15) == round(15.99 * 0.85, 2)


def test_calculate_bundle_discount_empty_items():
    assert calculate_bundle_discount([], 10) is None


def test_calculate_bundle_discount_zero_or_negative_percent():
    assert calculate_bundle_discount([10.0, 20.0], 0) is None
    assert calculate_bundle_discount([10.0, 20.0], -5) is None


def test_calculate_bundle_discount_hundred_percent():
    assert calculate_bundle_discount([10.0, 20.0], 100) == 0.0


def test_calculate_bundle_discount_invalid_prices():
    with pytest.raises(TypeError):
        calculate_bundle_discount(["a", "b"], 10)
