import pytest
from cart import clear_cart


def test_clear_cart_success():
    carts = {"u1": {"p1": {"price": 10, "quantity": 1}}}
    assert clear_cart(carts, "u1") == (True, "Cart cleared")
    assert carts["u1"] == {}


def test_clear_cart_user_remains_in_carts():
    carts = {"u1": {"p1": {"price": 10, "quantity": 1}}}
    clear_cart(carts, "u1")
    assert "u1" in carts


def test_clear_cart_already_empty():
    carts = {"u1": {}}
    assert clear_cart(carts, "u1") == (True, "Cart cleared")
    assert carts["u1"] == {}


def test_clear_cart_not_found():
    carts = {"u1": {"p1": {"price": 10, "quantity": 1}}}
    assert clear_cart(carts, "u2") == (False, "Cart not found")
    assert "u2" not in carts


def test_clear_cart_empty_carts_dict():
    carts = {}
    assert clear_cart(carts, "u1") == (False, "Cart not found")
    assert carts == {}


def test_clear_cart_does_not_affect_other_users():
    carts = {
        "u1": {"p1": {"price": 10, "quantity": 1}},
        "u2": {"p2": {"price": 5, "quantity": 2}},
    }
    clear_cart(carts, "u1")
    assert carts["u2"] == {"p2": {"price": 5, "quantity": 2}}


def test_clear_cart_twice():
    carts = {"u1": {"p1": {"price": 10, "quantity": 1}}}
    clear_cart(carts, "u1")
    assert clear_cart(carts, "u1") == (True, "Cart cleared")


def test_clear_cart_none_carts_raises():
    with pytest.raises(TypeError):
        clear_cart(None, "u1")


def test_clear_cart_unhashable_user_id_raises():
    with pytest.raises(TypeError):
        clear_cart({"u1": {}}, ["u1"])
