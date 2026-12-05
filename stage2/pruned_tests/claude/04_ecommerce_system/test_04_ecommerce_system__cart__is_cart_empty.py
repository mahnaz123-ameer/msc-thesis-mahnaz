import pytest
from cart import is_cart_empty


def test_cart_with_items_not_empty():
    assert is_cart_empty({"u1": {"p1": {"quantity": 1}}}, "u1") is False


def test_cart_with_many_items_not_empty():
    carts = {"u1": {"p1": {}, "p2": {}, "p3": {}}}
    assert is_cart_empty(carts, "u1") is False


def test_empty_cart_is_empty():
    assert is_cart_empty({"u1": {}}, "u1") is True


def test_unknown_user_is_empty():
    assert is_cart_empty({"u1": {"p1": {}}}, "u2") is True


def test_empty_carts_dict_is_empty():
    assert is_cart_empty({}, "u1") is True


def test_other_users_items_do_not_count():
    carts = {"u1": {}, "u2": {"p1": {}}}
    assert is_cart_empty(carts, "u1") is True


def test_none_carts_raises():
    with pytest.raises(AttributeError):
        is_cart_empty(None, "u1")


def test_cart_value_none_raises():
    with pytest.raises(TypeError):
        is_cart_empty({"u1": None}, "u1")


def test_unhashable_user_id_raises():
    with pytest.raises(TypeError):
        is_cart_empty({}, {"u1"})
