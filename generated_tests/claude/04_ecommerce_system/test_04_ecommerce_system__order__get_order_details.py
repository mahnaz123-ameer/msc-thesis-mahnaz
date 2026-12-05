import pytest
from order import get_order_details


def test_get_existing_order():
    orders = {"o1": {"total": 100, "status": "pending"}}
    assert get_order_details(orders, "o1") == {"total": 100, "status": "pending"}


def test_get_returns_same_object():
    details = {"total": 100}
    orders = {"o1": details}
    assert get_order_details(orders, "o1") is details


def test_get_one_of_many_orders():
    orders = {"o1": {"total": 1}, "o2": {"total": 2}}
    assert get_order_details(orders, "o2") == {"total": 2}


def test_get_missing_order_returns_none():
    assert get_order_details({"o1": {}}, "o2") is None


def test_get_from_empty_orders():
    assert get_order_details({}, "o1") is None


def test_get_integer_order_id():
    assert get_order_details({1: {"total": 5}}, 1) == {"total": 5}


def test_get_order_id_type_matters():
    assert get_order_details({1: {"total": 5}}, "1") is None


def test_get_none_orders_raises():
    with pytest.raises(AttributeError):
        get_order_details(None, "o1")


def test_get_unhashable_order_id_raises():
    with pytest.raises(TypeError):
        get_order_details({"o1": {}}, ["o1"])
