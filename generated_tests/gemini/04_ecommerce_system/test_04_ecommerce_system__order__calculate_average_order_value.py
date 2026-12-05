import pytest
from order import calculate_average_order_value


def test_single_delivered_order():
    orders = {
        "o1": {"status": "delivered", "total": 99.99},
    }
    assert calculate_average_order_value(orders) == 99.99


def test_multiple_delivered_orders():
    orders = {
        "o1": {"status": "delivered", "total": 100.0},
        "o2": {"status": "delivered", "total": 200.0},
        "o3": {"status": "delivered", "total": 300.0},
    }
    assert calculate_average_order_value(orders) == 200.0


def test_mixed_order_statuses_only_includes_delivered():
    orders = {
        "o1": {"status": "delivered", "total": 100.0},
        "o2": {"status": "pending", "total": 500.0},
        "o3": {"status": "cancelled", "total": 300.0},
        "o4": {"status": "shipped", "total": 250.0},
        "o5": {"status": "delivered", "total": 200.0},
    }
    assert calculate_average_order_value(orders) == 150.0


def test_integer_totals_and_extra_fields():
    orders = {
        "o1": {"status": "delivered", "total": 10, "customer": "Alice"},
        "o2": {"status": "delivered", "total": 20, "items": ["book"]},
    }
    result = calculate_average_order_value(orders)
    assert result == 15.0
    assert isinstance(result, float)


def test_rounding_to_two_decimal_places():
    orders = {
        "o1": {"status": "delivered", "total": 10.0},
        "o2": {"status": "delivered", "total": 20.0},
        "o3": {"status": "delivered", "total": 20.0},
    }
    assert calculate_average_order_value(orders) == 16.67


def test_empty_orders_returns_zero():
    result = calculate_average_order_value({})
    assert result == 0.0
    assert isinstance(result, float)


def test_no_delivered_orders_returns_zero():
    orders = {
        "o1": {"status": "pending", "total": 50.0},
        "o2": {"status": "cancelled", "total": 75.0},
    }
    result = calculate_average_order_value(orders)
    assert result == 0.0
    assert isinstance(result, float)


def test_delivered_orders_with_zero_totals():
    orders = {
        "o1": {"status": "delivered", "total": 0.0},
        "o2": {"status": "delivered", "total": 0},
    }
    assert calculate_average_order_value(orders) == 0.0


def test_delivered_orders_with_negative_totals():
    orders = {
        "o1": {"status": "delivered", "total": -10.0},
        "o2": {"status": "delivered", "total": 30.0},
    }
    assert calculate_average_order_value(orders) == 10.0


def test_status_is_case_sensitive():
    orders = {
        "o1": {"status": "Delivered", "total": 100.0},
        "o2": {"status": "DELIVERED", "total": 200.0},
    }
    assert calculate_average_order_value(orders) == 0.0


def test_non_delivered_order_missing_total_is_ignored():
    orders = {
        "o1": {"status": "pending"},
        "o2": {"status": "delivered", "total": 40.0},
    }
    assert calculate_average_order_value(orders) == 40.0


def test_invalid_orders_none_raises_attribute_error():
    with pytest.raises(AttributeError):
        calculate_average_order_value(None)


def test_invalid_orders_list_raises_attribute_error():
    orders = [{"status": "delivered", "total": 100.0}]
    with pytest.raises(AttributeError):
        calculate_average_order_value(orders)


def test_order_missing_status_raises_key_error():
    orders = {
        "o1": {"total": 100.0},
    }
    with pytest.raises(KeyError):
        calculate_average_order_value(orders)


def test_delivered_order_missing_total_raises_key_error():
    orders = {
        "o1": {"status": "delivered"},
    }
    with pytest.raises(KeyError):
        calculate_average_order_value(orders)


def test_non_subscriptable_order_entry_raises_type_error():
    orders = {
        "o1": None,
    }
    with pytest.raises(TypeError):
        calculate_average_order_value(orders)


def test_non_numeric_total_raises_type_error():
    orders = {
        "o1": {"status": "delivered", "total": "100.0"},
    }
    with pytest.raises(TypeError):
        calculate_average_order_value(orders)
