import pytest
from seller import calculate_seller_payout


def test_payout_electronics():
    assert calculate_seller_payout(1000, "electronics") == 920.0


def test_payout_beauty():
    assert calculate_seller_payout(1000, "beauty") == 850.0


def test_payout_unknown_category_default_rate():
    assert calculate_seller_payout(1000, "toys") == 900.0


def test_payout_case_insensitive_category():
    assert calculate_seller_payout(1000, "FOOD") == 950.0


def test_payout_with_shipping_subsidy():
    assert calculate_seller_payout(1000, "electronics", 20) == 900.0


def test_payout_with_shipping_subsidy_keyword():
    assert calculate_seller_payout(500, "books", shipping_subsidy=50) == 400.0


def test_payout_subsidy_exceeds_amount_clamped_to_zero():
    assert calculate_seller_payout(100, "books", 500) == 0


def test_payout_subsidy_equals_net():
    assert calculate_seller_payout(100, "books", 90) == 0


def test_payout_zero_sale():
    assert calculate_seller_payout(0, "electronics") == 0


def test_payout_negative_sale_clamped_to_zero():
    assert calculate_seller_payout(-100, "electronics") == 0


def test_payout_rounded():
    assert calculate_seller_payout(99.99, "clothing") == round(99.99 - round(99.99 * 0.12, 2), 2)


def test_payout_none_category_raises():
    with pytest.raises(AttributeError):
        calculate_seller_payout(100, None)


def test_payout_string_subsidy_raises():
    with pytest.raises(TypeError):
        calculate_seller_payout(100, "books", "10")
