import pytest
from cart import calculate_cart_subtotal


def make_carts():
    return {
        "u1": {
            "p1": {"price": 10.0, "quantity": 2},
            "p2": {"price": 5.5, "quantity": 3},
        },
        "u2": {},
    }


def test_subtotal_multiple_items():
    assert calculate_cart_subtotal(make_carts(), "u1") == 36.5


def test_subtotal_single_item():
    carts = {"u1": {"p1": {"price": 99.99, "quantity": 1}}}
    assert calculate_cart_subtotal(carts, "u1") == 99.99


def test_subtotal_empty_cart_is_zero():
    assert calculate_cart_subtotal(make_carts(), "u2") == 0


def test_subtotal_unknown_user_is_zero():
    assert calculate_cart_subtotal(make_carts(), "nobody") == 0


def test_subtotal_empty_carts_dict():
    assert calculate_cart_subtotal({}, "u1") == 0


def test_subtotal_zero_quantity_item():
    carts = {"u1": {"p1": {"price": 50, "quantity": 0}}}
    assert calculate_cart_subtotal(carts, "u1") == 0


def test_subtotal_rounds_to_two_decimals():
    carts = {"u1": {"p1": {"price": 0.1, "quantity": 3}}}
    assert calculate_cart_subtotal(carts, "u1") == 0.3


def test_subtotal_does_not_modify_cart():
    carts = make_carts()
    calculate_cart_subtotal(carts, "u1")
    assert carts == make_carts()


def test_subtotal_item_missing_price_raises():
    carts = {"u1": {"p1": {"quantity": 2}}}
    with pytest.raises(KeyError):
        calculate_cart_subtotal(carts, "u1")


def test_subtotal_item_missing_quantity_raises():
    carts = {"u1": {"p1": {"price": 2}}}
    with pytest.raises(KeyError):
        calculate_cart_subtotal(carts, "u1")


def test_subtotal_non_numeric_price_raises():
    carts = {"u1": {"p1": {"price": "10", "quantity": 2}}}
    with pytest.raises(TypeError):
        calculate_cart_subtotal(carts, "u1")


def test_subtotal_none_carts_raises():
    with pytest.raises(AttributeError):
        calculate_cart_subtotal(None, "u1")
