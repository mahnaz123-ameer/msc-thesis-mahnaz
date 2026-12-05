import pytest
from cart import get_cart_items


def test_get_items_existing_user():
    items = {"p1": {"price": 10, "quantity": 2}}
    carts = {"u1": items}
    assert get_cart_items(carts, "u1") == {"p1": {"price": 10, "quantity": 2}}


def test_get_items_returns_same_object():
    items = {"p1": {"price": 10, "quantity": 2}}
    carts = {"u1": items}
    assert get_cart_items(carts, "u1") is items


def test_get_items_multiple_products():
    carts = {"u1": {"p1": {"price": 1, "quantity": 1}, "p2": {"price": 2, "quantity": 3}}}
    result = get_cart_items(carts, "u1")
    assert set(result.keys()) == {"p1", "p2"}


def test_get_items_empty_cart():
    assert get_cart_items({"u1": {}}, "u1") == {}


def test_get_items_unknown_user_returns_empty_dict():
    assert get_cart_items({"u1": {"p1": {}}}, "u2") == {}


def test_get_items_empty_carts():
    assert get_cart_items({}, "u1") == {}


def test_get_items_does_not_add_user():
    carts = {}
    get_cart_items(carts, "u1")
    assert carts == {}


def test_get_items_integer_user_id():
    carts = {1: {"p1": {"price": 5, "quantity": 1}}}
    assert get_cart_items(carts, 1) == {"p1": {"price": 5, "quantity": 1}}


def test_get_items_none_carts_raises():
    with pytest.raises(AttributeError):
        get_cart_items(None, "u1")


def test_get_items_unhashable_user_id_raises():
    with pytest.raises(TypeError):
        get_cart_items({"u1": {}}, ["u1"])
