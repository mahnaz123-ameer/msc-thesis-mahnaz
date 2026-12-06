import pytest
from cart import get_cart_product_ids


def test_product_ids_multiple():
    carts = {"u1": {"p1": {"quantity": 1}, "p2": {"quantity": 2}}}
    assert get_cart_product_ids(carts, "u1") == ["p1", "p2"]


def test_product_ids_preserve_insertion_order():
    carts = {"u1": {"z": {}, "a": {}, "m": {}}}
    assert get_cart_product_ids(carts, "u1") == ["z", "a", "m"]


def test_product_ids_single():
    assert get_cart_product_ids({"u1": {"p1": {}}}, "u1") == ["p1"]


def test_product_ids_returns_list():
    result = get_cart_product_ids({"u1": {"p1": {}}}, "u1")
    assert isinstance(result, list)


def test_product_ids_empty_cart():
    assert get_cart_product_ids({"u1": {}}, "u1") == []


def test_product_ids_unknown_user():
    assert get_cart_product_ids({"u1": {"p1": {}}}, "u2") == []


def test_product_ids_empty_carts():
    assert get_cart_product_ids({}, "u1") == []


def test_product_ids_modifying_result_does_not_change_cart():
    carts = {"u1": {"p1": {}}}
    result = get_cart_product_ids(carts, "u1")
    result.append("p2")
    assert list(carts["u1"].keys()) == ["p1"]


def test_product_ids_none_carts_raises():
    with pytest.raises(AttributeError):
        get_cart_product_ids(None, "u1")


def test_product_ids_cart_value_not_dict_raises():
    with pytest.raises(AttributeError):
        get_cart_product_ids({"u1": ["p1"]}, "u1")
