import pytest
from cart import merge_carts


def test_merge_into_empty_user():
    carts = {"guest": {"p1": {"quantity": 2, "price": 10}}}
    assert merge_carts(carts, "guest", "u1") == (True, "Carts merged")
    assert carts == {"u1": {"p1": {"quantity": 2, "price": 10}}}


def test_merge_sums_quantities():
    carts = {
        "guest": {"p1": {"quantity": 2, "price": 10}},
        "u1": {"p1": {"quantity": 3, "price": 10}},
    }
    merge_carts(carts, "guest", "u1")
    assert carts["u1"]["p1"]["quantity"] == 5


def test_merge_keeps_user_items():
    carts = {
        "guest": {"p2": {"quantity": 1, "price": 5}},
        "u1": {"p1": {"quantity": 3, "price": 10}},
    }
    merge_carts(carts, "guest", "u1")
    assert set(carts["u1"]) == {"p1", "p2"}


def test_guest_cart_deleted():
    carts = {"guest": {"p1": {"quantity": 1, "price": 1}}}
    merge_carts(carts, "guest", "u1")
    assert "guest" not in carts


def test_no_guest_cart():
    carts = {"u1": {"p1": {"quantity": 1, "price": 1}}}
    assert merge_carts(carts, "guest", "u1") == (True, "Nothing to merge")
    assert carts == {"u1": {"p1": {"quantity": 1, "price": 1}}}


def test_empty_guest_cart():
    carts = {"guest": {}}
    assert merge_carts(carts, "guest", "u1") == (True, "Carts merged")
    assert "guest" not in carts
    assert "u1" not in carts


def test_empty_carts():
    assert merge_carts({}, "g", "u") == (True, "Nothing to merge")


def test_invalid_items_skipped():
    carts = {"guest": {"p1": {"quantity": 0, "price": 10}, "p2": {"quantity": 1, "price": 10}}}
    merge_carts(carts, "guest", "u1")
    assert set(carts["u1"]) == {"p2"}


def test_user_price_preserved():
    carts = {
        "guest": {"p1": {"quantity": 1, "price": 99}},
        "u1": {"p1": {"quantity": 1, "price": 10}},
    }
    merge_carts(carts, "guest", "u1")
    assert carts["u1"]["p1"]["price"] == 10


def test_missing_quantity_raises():
    carts = {"guest": {"p1": {"price": 10}}}
    with pytest.raises(KeyError):
        merge_carts(carts, "guest", "u1")


def test_none_carts_raises():
    with pytest.raises(TypeError):
        merge_carts(None, "g", "u")
