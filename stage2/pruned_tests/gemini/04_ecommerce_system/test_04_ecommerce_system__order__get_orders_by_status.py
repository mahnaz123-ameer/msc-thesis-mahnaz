import pytest
from order import get_orders_by_status


def test_single_matching_order():
    orders = {
        "ord-1": {"status": "pending", "total": 50.0},
        "ord-2": {"status": "shipped", "total": 120.0},
        "ord-3": {"status": "delivered", "total": 30.0},
    }
    result = get_orders_by_status(orders, "shipped")
    assert result == {"ord-2": {"status": "shipped", "total": 120.0}}


def test_multiple_matching_orders():
    orders = {
        "ord-1": {"status": "pending", "total": 10.0},
        "ord-2": {"status": "cancelled", "total": 20.0},
        "ord-3": {"status": "pending", "total": 30.0},
    }
    result = get_orders_by_status(orders, "pending")
    assert result == {
        "ord-1": {"status": "pending", "total": 10.0},
        "ord-3": {"status": "pending", "total": 30.0},
    }


def test_all_orders_match():
    orders = {
        "ord-1": {"status": "delivered", "items": ["book"]},
        "ord-2": {"status": "delivered", "items": ["pen"]},
    }
    result = get_orders_by_status(orders, "delivered")
    assert result == orders
    assert result is not orders


def test_no_matching_orders():
    orders = {
        "ord-1": {"status": "pending"},
        "ord-2": {"status": "shipped"},
    }
    result = get_orders_by_status(orders, "cancelled")
    assert result == {}


def test_empty_orders_dict():
    result = get_orders_by_status({}, "pending")
    assert result == {}


def test_status_is_case_sensitive():
    orders = {
        "ord-1": {"status": "Pending"},
        "ord-2": {"status": "pending"},
    }
    result = get_orders_by_status(orders, "pending")
    assert result == {"ord-2": {"status": "pending"}}


def test_status_with_whitespace_does_not_match():
    orders = {
        "ord-1": {"status": "pending "},
        "ord-2": {"status": " pending"},
    }
    result = get_orders_by_status(orders, "pending")
    assert result == {}


def test_non_string_order_ids_and_status_values():
    orders = {
        1: {"status": None, "total": 0},
        2: {"status": 200, "total": 45},
        3: {"status": "active", "total": 99},
    }
    assert get_orders_by_status(orders, None) == {1: {"status": None, "total": 0}}
    assert get_orders_by_status(orders, 200) == {2: {"status": 200, "total": 45}}


def test_does_not_mutate_input_orders():
    orders = {
        "ord-1": {"status": "pending", "total": 15.0},
        "ord-2": {"status": "shipped", "total": 25.0},
    }
    snapshot = {k: v.copy() for k, v in orders.items()}
    result = get_orders_by_status(orders, "pending")
    result.pop("ord-1")
    assert orders == snapshot


def test_orders_is_none_raises_attribute_error():
    with pytest.raises(AttributeError):
        get_orders_by_status(None, "pending")


@pytest.mark.parametrize("invalid_orders", [[], "pending", 123, {("a", "b")}])
def test_orders_without_items_method_raises_attribute_error(invalid_orders):
    with pytest.raises(AttributeError):
        get_orders_by_status(invalid_orders, "pending")


def test_order_missing_status_key_raises_key_error():
    orders = {
        "ord-1": {"status": "pending"},
        "ord-2": {"total": 100.0},
    }
    with pytest.raises(KeyError):
        get_orders_by_status(orders, "pending")


@pytest.mark.parametrize("invalid_order_value", [None, 42, ["pending"], "pending"])
def test_non_mapping_order_value_raises_type_error(invalid_order_value):
    orders = {"ord-1": invalid_order_value}
    with pytest.raises(TypeError):
        get_orders_by_status(orders, "pending")


def test_missing_required_argument_raises_type_error():
    with pytest.raises(TypeError):
        get_orders_by_status({})
