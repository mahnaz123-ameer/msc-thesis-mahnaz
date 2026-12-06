import pytest
from order import calculate_average_order_value


def test_average_of_delivered_orders():
    orders = {
        "o1": {"total": 100.0, "status": "delivered"},
        "o2": {"total": 200.0, "status": "delivered"},
    }
    assert calculate_average_order_value(orders) == 150.0


def test_ignores_non_delivered_orders():
    orders = {
        "o1": {"total": 100.0, "status": "delivered"},
        "o2": {"total": 999.0, "status": "pending"},
        "o3": {"total": 500.0, "status": "cancelled"},
        "o4": {"total": 300.0, "status": "shipped"},
    }
    assert calculate_average_order_value(orders) == 100.0


def test_result_rounded_to_two_decimals():
    orders = {
        "o1": {"total": 10, "status": "delivered"},
        "o2": {"total": 10, "status": "delivered"},
        "o3": {"total": 11, "status": "delivered"},
    }
    assert calculate_average_order_value(orders) == 10.33


def test_single_delivered_order():
    orders = {"o1": {"total": 42.5, "status": "delivered"}}
    assert calculate_average_order_value(orders) == 42.5


def test_empty_orders_returns_zero():
    result = calculate_average_order_value({})
    assert result == 0.0
    assert isinstance(result, float)


def test_no_delivered_orders_returns_zero():
    orders = {"o1": {"total": 50, "status": "pending"}}
    assert calculate_average_order_value(orders) == 0.0


def test_zero_totals():
    orders = {
        "o1": {"total": 0, "status": "delivered"},
        "o2": {"total": 0, "status": "delivered"},
    }
    assert calculate_average_order_value(orders) == 0


def test_status_is_case_sensitive():
    orders = {"o1": {"total": 50, "status": "Delivered"}}
    assert calculate_average_order_value(orders) == 0.0


def test_missing_status_key_raises():
    orders = {"o1": {"total": 50}}
    with pytest.raises(KeyError):
        calculate_average_order_value(orders)


def test_missing_total_on_delivered_raises():
    orders = {"o1": {"status": "delivered"}}
    with pytest.raises(KeyError):
        calculate_average_order_value(orders)


def test_non_numeric_total_raises():
    orders = {"o1": {"total": "100", "status": "delivered"}}
    with pytest.raises(TypeError):
        calculate_average_order_value(orders)
