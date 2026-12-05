import pytest
from cart import remove_from_cart


def _carts():
    return {"u1": {"p1": {"quantity": 1, "price": 10}, "p2": {"quantity": 2, "price": 5}}}


def test_remove_success():
    carts = _carts()
    assert remove_from_cart(carts, "u1", "p1") == (True, "Item removed")
    assert "p1" not in carts["u1"]
    assert "p2" in carts["u1"]


def test_remove_last_item_leaves_empty_cart():
    carts = {"u1": {"p1": {"quantity": 1, "price": 10}}}
    remove_from_cart(carts, "u1", "p1")
    assert carts == {"u1": {}}


def test_user_not_found():
    assert remove_from_cart(_carts(), "u2", "p1") == (False, "Item not in cart")


def test_product_not_in_cart():
    carts = _carts()
    assert remove_from_cart(carts, "u1", "p9") == (False, "Item not in cart")
    assert len(carts["u1"]) == 2


def test_remove_twice():
    carts = _carts()
    remove_from_cart(carts, "u1", "p1")
    assert remove_from_cart(carts, "u1", "p1") == (False, "Item not in cart")


def test_empty_carts():
    assert remove_from_cart({}, "u1", "p1") == (False, "Item not in cart")


def test_other_users_unaffected():
    carts = _carts()
    carts["u2"] = {"p1": {"quantity": 1, "price": 10}}
    remove_from_cart(carts, "u1", "p1")
    assert "p1" in carts["u2"]


def test_none_carts_raises():
    with pytest.raises(TypeError):
        remove_from_cart(None, "u1", "p1")
