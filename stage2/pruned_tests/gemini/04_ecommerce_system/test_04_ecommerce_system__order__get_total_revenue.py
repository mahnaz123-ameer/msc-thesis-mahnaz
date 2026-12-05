import pytest

from order import get_total_revenue


def test_single_delivered_order():
    orders = {"ord_1": {"status": "delivered", "total": 49.99}}
    assert get_total_revenue(orders) == 49.99


def test_multiple_delivered_orders():
    orders = {
        "ord_1": {"status": "delivered", "total": 25.50},
        "ord_2": {"status": "delivered", "total": 74.50},
        "ord_3": {"status": "delivered", "total": 10},
    }
    assert get_total_revenue(orders) == 110.0


def test_mixed_order_statuses_filters_only_delivered():
    orders = {
        "ord_1": {"status": "delivered", "total": 100.0},
        "ord_2": {"status": "pending", "total": 50.0},
        "ord_3": {"status": "cancelled", "total": 75.0},
        "ord_4": {"status": "shipped", "total": 30.0},
        "ord_5": {"status": "delivered", "total": 20.5},
    }
    assert get_total_revenue(orders) == 120.5


def test_extra_fields_in_order_are_ignored():
    orders = {
        "ord_1": {
            "id": 1,
            "customer": "Alice",
            "status": "delivered",
            "total": 42.0,
            "items": ["book"],
        }
    }
    assert get_total_revenue(orders) == 42.0


def test_rounds_to_two_decimal_places():
    orders = {
        "ord_1": {"status": "delivered", "total": 0.1},
        "ord_2": {"status": "delivered", "total": 0.2},
    }
    assert get_total_revenue(orders) == 0.3

    orders_more_decimals = {
        "ord_1": {"status": "delivered", "total": 1.114},
        "ord_2": {"status": "delivered", "total": 2.224},
    }
    assert get_total_revenue(orders_more_decimals) == 3.34


def test_empty_orders_returns_zero():
    assert get_total_revenue({}) == 0


def test_no_delivered_orders_returns_zero():
    orders = {
        "ord_1": {"status": "pending", "total": 15.0},
        "ord_2": {"status": "cancelled", "total": 25.0},
    }
    assert get_total_revenue(orders) == 0


def test_delivered_order_with_zero_total():
    orders = {"ord_1": {"status": "delivered", "total": 0}}
    assert get_total_revenue(orders) == 0


def test_delivered_orders_with_negative_totals():
    orders = {
        "ord_1": {"status": "delivered", "total": 100.0},
        "ord_2": {"status": "delivered", "total": -25.5},
    }
    assert get_total_revenue(orders) == 74.5


def test_status_matching_is_case_sensitive():
    orders = {
        "ord_1": {"status": "Delivered", "total": 50.0},
        "ord_2": {"status": "DELIVERED", "total": 50.0},
        "ord_3": {"status": "delivered ", "total": 50.0},
    }
    assert get_total_revenue(orders) == 0


def test_non_delivered_order_without_total_does_not_fail():
    orders = {
        "ord_1": {"status": "pending"},
        "ord_2": {"status": "delivered", "total": 15.0},
    }
    assert get_total_revenue(orders) == 15.0


def test_none_orders_raises_attribute_error():
    with pytest.raises(AttributeError):
        get_total_revenue(None)


def test_non_dict_orders_raises_attribute_error():
    with pytest.raises(AttributeError):
        get_total_revenue([{"status": "delivered", "total": 10.0}])


def test_non_dict_order_entry_raises_type_error():
    with pytest.raises(TypeError):
        get_total_revenue({"ord_1": None})


def test_missing_status_key_raises_key_error():
    with pytest.raises(KeyError):
        get_total_revenue({"ord_1": {"total": 10.0}})


def test_missing_total_key_on_delivered_order_raises_key_error():
    with pytest.raises(KeyError):
        get_total_revenue({"ord_1": {"status": "delivered"}})


def test_non_numeric_total_raises_type_error():
    with pytest.raises(TypeError):
        get_total_revenue({"ord_1": {"status": "delivered", "total": "10.00"}})

    with pytest.raises(TypeError):
        get_total_revenue({"ord_1": {"status": "delivered", "total": None}})
