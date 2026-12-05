import pytest
from cart import update_cart_quantity


def _carts():
    return {"u1": {"p1": {"quantity": 1, "price": 10}, "p2": {"quantity": 2, "price": 5}}}


def test_update_success():
    carts = _carts()
    assert update_cart_quantity(carts, "u1", "p1", 5) == (True, "Quantity updated")
    assert carts["u1"]["p1"]["quantity"] == 5


def test_update_sets_not_adds():
    carts = _carts()
    update_cart_quantity(carts, "u1", "p2", 1)
    assert carts["u1"]["p2"]["quantity"] == 1


def test_price_unchanged():
    carts = _carts()
    update_cart_quantity(carts, "u1", "p1", 7)
    assert carts["u1"]["p1"]["price"] == 10


def test_zero_removes_item():
    carts = _carts()
    assert update_cart_quantity(carts, "u1", "p1", 0) == (True, "Item removed")
    assert "p1" not in carts["u1"]


def test_negative_removes_item():
    carts = _carts()
    assert update_cart_quantity(carts, "u1", "p2", -3) == (True, "Item removed")
    assert "p2" not in carts["u1"]


def test_user_not_found():
    assert update_cart_quantity(_carts(), "u9", "p1", 2) == (False, "Item not in cart")


def test_product_not_found():
    carts = _carts()
    assert update_cart_quantity(carts, "u1", "p9", 2) == (False, "Item not in cart")
    assert "p9" not in carts["u1"]


def test_product_not_found_with_zero():
    assert update_cart_quantity(_carts(), "u1", "p9", 0) == (False, "Item not in cart")


def test_one_is_valid():
    carts = _carts()
    assert update_cart_quantity(carts, "u1", "p2", 1)[0] is True


def test_large_quantity():
    carts = _carts()
    update_cart_quantity(carts, "u1", "p1", 10**6)
    assert carts["u1"]["p1"]["quantity"] == 10**6


def test_none_quantity_raises():
    with pytest.raises(TypeError):
        update_cart_quantity(_carts(), "u1", "p1", None)


def test_none_carts_raises():
    with pytest.raises(TypeError):
        update_cart_quantity(None, "u1", "p1", 1)
