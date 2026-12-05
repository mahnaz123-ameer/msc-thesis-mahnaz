import pytest
from cart import calculate_cart_item_count


def test_single_item():
    carts = {"U1": {"P1": {"quantity": 3, "price": 10.0}}}
    assert calculate_cart_item_count(carts, "U1") == 3


def test_multiple_items_summed():
    carts = {"U1": {"P1": {"quantity": 2}, "P2": {"quantity": 5}, "P3": {"quantity": 1}}}
    assert calculate_cart_item_count(carts, "U1") == 8


def test_empty_cart_is_zero():
    assert calculate_cart_item_count({"U1": {}}, "U1") == 0


def test_unknown_user_is_zero():
    assert calculate_cart_item_count({"U1": {"P1": {"quantity": 2}}}, "U2") == 0


def test_no_carts_at_all_is_zero():
    assert calculate_cart_item_count({}, "U1") == 0


def test_only_requested_user_counted():
    carts = {"U1": {"P1": {"quantity": 2}}, "U2": {"P1": {"quantity": 7}}}
    assert calculate_cart_item_count(carts, "U1") == 2
    assert calculate_cart_item_count(carts, "U2") == 7


def test_zero_quantity_item():
    carts = {"U1": {"P1": {"quantity": 0}, "P2": {"quantity": 4}}}
    assert calculate_cart_item_count(carts, "U1") == 4


def test_large_quantities():
    carts = {"U1": {f"P{i}": {"quantity": 1000} for i in range(100)}}
    assert calculate_cart_item_count(carts, "U1") == 100000


def test_returns_int():
    carts = {"U1": {"P1": {"quantity": 2}}}
    assert isinstance(calculate_cart_item_count(carts, "U1"), int)


def test_does_not_modify_cart():
    carts = {"U1": {"P1": {"quantity": 2}}}
    calculate_cart_item_count(carts, "U1")
    assert carts == {"U1": {"P1": {"quantity": 2}}}


def test_missing_quantity_key_raises():
    with pytest.raises(KeyError):
        calculate_cart_item_count({"U1": {"P1": {"price": 5}}}, "U1")


def test_non_numeric_quantity_raises():
    with pytest.raises(TypeError):
        calculate_cart_item_count({"U1": {"P1": {"quantity": "2"}}}, "U1")
