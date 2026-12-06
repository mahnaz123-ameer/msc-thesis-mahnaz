import pytest
from order import get_total_revenue


def test_sum_of_delivered_orders():
    orders = {
        "o1": {"total": 100, "status": "delivered"},
        "o2": {"total": 250.5, "status": "delivered"},
    }
    assert get_total_revenue(orders) == 350.5


def test_ignores_other_statuses():
    orders = {
        "o1": {"total": 100, "status": "delivered"},
        "o2": {"total": 999, "status": "cancelled"},
        "o3": {"total": 50, "status": "placed"},
        "o4": {"total": 70, "status": "returned"},
    }
    assert get_total_revenue(orders) == 100


def test_rounding_to_two_decimals():
    orders = {
        "o1": {"total": 0.1, "status": "delivered"},
        "o2": {"total": 0.2, "status": "delivered"},
    }
    assert get_total_revenue(orders) == 0.3


def test_rounds_long_decimal():
    orders = {"o1": {"total": 10.4567, "status": "delivered"}}
    assert get_total_revenue(orders) == 10.46


def test_empty_orders_is_zero():
    assert get_total_revenue({}) == 0


def test_no_delivered_orders_is_zero():
    assert get_total_revenue({"o1": {"total": 10, "status": "shipped"}}) == 0


def test_missing_total_on_delivered_raises():
    with pytest.raises(KeyError):
        get_total_revenue({"o1": {"status": "delivered"}})


def test_non_numeric_total_raises():
    with pytest.raises(TypeError):
        get_total_revenue({"o1": {"total": "10", "status": "delivered"}})
