import pytest
from order import get_top_customers


def test_single_delivered_order():
    orders = {
        "o1": {"user_id": "u1", "status": "delivered", "total": 50},
    }
    assert get_top_customers(orders) == [("u1", 50)]


def test_aggregates_multiple_orders_per_customer():
    orders = {
        "o1": {"user_id": "u1", "status": "delivered", "total": 25},
        "o2": {"user_id": "u1", "status": "delivered", "total": 75},
        "o3": {"user_id": "u2", "status": "delivered", "total": 60},
    }
    assert get_top_customers(orders) == [("u1", 100), ("u2", 60)]


def test_ignores_non_delivered_orders():
    orders = {
        "o1": {"user_id": "u1", "status": "delivered", "total": 40},
        "o2": {"user_id": "u1", "status": "cancelled", "total": 500},
        "o3": {"user_id": "u2", "status": "pending", "total": 200},
        "o4": {"user_id": "u3", "status": "shipped", "total": 150},
        "o5": {"user_id": "u4", "status": "refunded", "total": 300},
    }
    assert get_top_customers(orders) == [("u1", 40)]


def test_sorts_descending_by_total_spend():
    orders = {
        "o1": {"user_id": "u1", "status": "delivered", "total": 10},
        "o2": {"user_id": "u2", "status": "delivered", "total": 300},
        "o3": {"user_id": "u3", "status": "delivered", "total": 150},
    }
    assert get_top_customers(orders) == [("u2", 300), ("u3", 150), ("u1", 10)]


def test_default_top_n_limits_to_ten():
    orders = {
        f"o{i}": {"user_id": f"u{i}", "status": "delivered", "total": i * 10}
        for i in range(1, 15)
    }
    result = get_top_customers(orders)
    assert len(result) == 10
    assert result[0] == ("u14", 140)
    assert result[-1] == ("u5", 50)


def test_custom_top_n():
    orders = {
        "o1": {"user_id": "u1", "status": "delivered", "total": 100},
        "o2": {"user_id": "u2", "status": "delivered", "total": 300},
        "o3": {"user_id": "u3", "status": "delivered", "total": 200},
    }
    assert get_top_customers(orders, top_n=2) == [("u2", 300), ("u3", 200)]


def test_top_n_larger_than_customer_count():
    orders = {
        "o1": {"user_id": "u1", "status": "delivered", "total": 50},
        "o2": {"user_id": "u2", "status": "delivered", "total": 80},
    }
    assert get_top_customers(orders, top_n=5) == [("u2", 80), ("u1", 50)]


def test_floating_point_totals():
    orders = {
        "o1": {"user_id": "u1", "status": "delivered", "total": 19.99},
        "o2": {"user_id": "u1", "status": "delivered", "total": 30.01},
        "o3": {"user_id": "u2", "status": "delivered", "total": 49.50},
    }
    result = get_top_customers(orders)
    assert result[0][0] == "u1"
    assert result[0][1] == pytest.approx(50.0)
    assert result[1] == ("u2", 49.50)


def test_tied_spend_preserves_insertion_order():
    orders = {
        "o1": {"user_id": "u1", "status": "delivered", "total": 100},
        "o2": {"user_id": "u2", "status": "delivered", "total": 100},
    }
    assert get_top_customers(orders) == [("u1", 100), ("u2", 100)]


def test_empty_orders():
    assert get_top_customers({}) == []


def test_no_delivered_orders():
    orders = {
        "o1": {"user_id": "u1", "status": "pending", "total": 100},
        "o2": {"user_id": "u2", "status": "cancelled", "total": 200},
    }
    assert get_top_customers(orders) == []


def test_top_n_zero_returns_empty():
    orders = {
        "o1": {"user_id": "u1", "status": "delivered", "total": 100},
    }
    assert get_top_customers(orders, top_n=0) == []


def test_top_n_negative_slices_from_end():
    orders = {
        "o1": {"user_id": "u1", "status": "delivered", "total": 100},
        "o2": {"user_id": "u2", "status": "delivered", "total": 200},
        "o3": {"user_id": "u3", "status": "delivered", "total": 50},
    }
    assert get_top_customers(orders, top_n=-1) == [("u2", 200), ("u1", 100)]


def test_zero_and_negative_totals():
    orders = {
        "o1": {"user_id": "u1", "status": "delivered", "total": 0},
        "o2": {"user_id": "u2", "status": "delivered", "total": -20},
        "o3": {"user_id": "u3", "status": "delivered", "total": 10},
    }
    assert get_top_customers(orders) == [("u3", 10), ("u1", 0), ("u2", -20)]


def test_status_is_case_sensitive():
    orders = {
        "o1": {"user_id": "u1", "status": "Delivered", "total": 100},
        "o2": {"user_id": "u2", "status": "DELIVERED", "total": 200},
    }
    assert get_top_customers(orders) == []


def test_does_not_mutate_input():
    orders = {
        "o1": {"user_id": "u1", "status": "delivered", "total": 50},
    }
    snapshot = {"o1": dict(orders["o1"])}
    get_top_customers(orders)
    assert orders == snapshot


def test_invalid_orders_none_raises():
    with pytest.raises(AttributeError):
        get_top_customers(None)


def test_invalid_orders_list_raises():
    with pytest.raises(AttributeError):
        get_top_customers([{"user_id": "u1", "status": "delivered", "total": 10}])


def test_invalid_order_entry_not_subscriptable_raises():
    with pytest.raises(TypeError):
        get_top_customers({"o1": None})


def test_missing_status_key_raises():
    with pytest.raises(KeyError):
        get_top_customers({"o1": {"user_id": "u1", "total": 50}})


def test_missing_user_id_key_on_delivered_order_raises():
    with pytest.raises(KeyError):
        get_top_customers({"o1": {"status": "delivered", "total": 50}})


def test_missing_total_key_on_delivered_order_raises():
    with pytest.raises(KeyError):
        get_top_customers({"o1": {"user_id": "u1", "status": "delivered"}})


def test_non_numeric_total_raises():
    with pytest.raises(TypeError):
        get_top_customers({"o1": {"user_id": "u1", "status": "delivered", "total": "50"}})


def test_unhashable_user_id_raises():
    with pytest.raises(TypeError):
        get_top_customers({"o1": {"user_id": ["u1"], "status": "delivered", "total": 50}})


def test_invalid_top_n_type_raises():
    orders = {
        "o1": {"user_id": "u1", "status": "delivered", "total": 50},
    }
    with pytest.raises(TypeError):
        get_top_customers(orders, top_n="2")
