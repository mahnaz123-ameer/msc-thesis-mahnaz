import pytest
from order import get_pending_orders


def test_get_pending_orders_mixed_statuses():
    orders = {
        "ord-1": {"status": "placed", "total": 50.0},
        "ord-2": {"status": "confirmed", "total": 75.0},
        "ord-3": {"status": "packed", "total": 120.0},
        "ord-4": {"status": "shipped", "total": 30.0},
        "ord-5": {"status": "delivered", "total": 90.0},
        "ord-6": {"status": "cancelled", "total": 15.0},
    }

    result = get_pending_orders(orders)

    assert result == {
        "ord-1": {"status": "placed", "total": 50.0},
        "ord-2": {"status": "confirmed", "total": 75.0},
        "ord-3": {"status": "packed", "total": 120.0},
    }


@pytest.mark.parametrize("status", ["placed", "confirmed", "packed"])
def test_get_pending_orders_each_pending_status(status):
    orders = {"ord-1": {"status": status, "items": ["book"]}}

    result = get_pending_orders(orders)

    assert result == {"ord-1": {"status": status, "items": ["book"]}}


def test_get_pending_orders_none_pending():
    orders = {
        "ord-1": {"status": "shipped"},
        "ord-2": {"status": "delivered"},
        "ord-3": {"status": "cancelled"},
        "ord-4": {"status": "returned"},
    }

    assert get_pending_orders(orders) == {}


def test_get_pending_orders_empty_dict():
    assert get_pending_orders({}) == {}


def test_get_pending_orders_does_not_mutate_input():
    orders = {
        "ord-1": {"status": "placed"},
        "ord-2": {"status": "shipped"},
    }
    original = dict(orders)

    result = get_pending_orders(orders)
    result["ord-3"] = {"status": "packed"}

    assert orders == original


@pytest.mark.parametrize(
    "status",
    ["Placed", "PLACED", "Confirmed", "PACKED", " placed", "placed ", "", None, 123, []],
)
def test_get_pending_orders_excludes_non_matching_statuses(status):
    orders = {"ord-1": {"status": status}}

    assert get_pending_orders(orders) == {}


def test_get_pending_orders_non_string_order_ids():
    orders = {
        1: {"status": "placed"},
        2: {"status": "shipped"},
        (3, "a"): {"status": "packed"},
    }

    result = get_pending_orders(orders)

    assert result == {
        1: {"status": "placed"},
        (3, "a"): {"status": "packed"},
    }


@pytest.mark.parametrize("invalid_orders", [None, [], "orders", 123, set()])
def test_get_pending_orders_invalid_orders_type_raises_attribute_error(invalid_orders):
    with pytest.raises(AttributeError):
        get_pending_orders(invalid_orders)


def test_get_pending_orders_missing_status_key_raises_key_error():
    orders = {"ord-1": {"total": 42.0}}

    with pytest.raises(KeyError):
        get_pending_orders(orders)


@pytest.mark.parametrize("invalid_order_value", [None, 42, ["placed"], "placed"])
def test_get_pending_orders_invalid_order_value_raises_type_error(invalid_order_value):
    orders = {"ord-1": invalid_order_value}

    with pytest.raises(TypeError):
        get_pending_orders(orders)
