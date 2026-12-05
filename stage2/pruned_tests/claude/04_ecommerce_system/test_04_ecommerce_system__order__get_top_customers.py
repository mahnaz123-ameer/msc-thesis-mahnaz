import pytest
from order import get_top_customers


def make(user, total, status="delivered"):
    return {"user_id": user, "total": total, "status": status}


def test_aggregates_and_sorts_by_spend():
    orders = {
        "o1": make("u1", 100),
        "o2": make("u2", 300),
        "o3": make("u1", 250),
        "o4": make("u3", 50),
    }
    assert get_top_customers(orders) == [("u1", 350), ("u2", 300), ("u3", 50)]


def test_only_delivered_orders_count():
    orders = {
        "o1": make("u1", 100),
        "o2": make("u2", 1000, "pending"),
        "o3": make("u2", 20),
        "o4": make("u3", 500, "cancelled"),
    }
    assert get_top_customers(orders) == [("u1", 100), ("u2", 20)]


def test_top_n_limits_results():
    orders = {f"o{i}": make(f"u{i}", i * 10) for i in range(1, 6)}
    assert get_top_customers(orders, top_n=2) == [("u5", 50), ("u4", 40)]


def test_default_top_n_is_ten():
    orders = {f"o{i}": make(f"u{i}", i) for i in range(1, 16)}
    result = get_top_customers(orders)
    assert len(result) == 10
    assert result[0] == ("u15", 15)
    assert result[-1] == ("u6", 6)


def test_top_n_larger_than_customers():
    orders = {"o1": make("u1", 10)}
    assert get_top_customers(orders, top_n=5) == [("u1", 10)]


def test_top_n_zero_returns_empty():
    orders = {"o1": make("u1", 10)}
    assert get_top_customers(orders, top_n=0) == []


def test_empty_orders():
    assert get_top_customers({}) == []


def test_no_delivered_orders():
    orders = {"o1": make("u1", 10, "shipped")}
    assert get_top_customers(orders) == []


def test_float_totals():
    orders = {"o1": make("u1", 10.5), "o2": make("u1", 0.25)}
    assert get_top_customers(orders) == [("u1", 10.75)]


def test_missing_user_id_on_delivered_raises():
    with pytest.raises(KeyError):
        get_top_customers({"o1": {"status": "delivered", "total": 5}})


def test_missing_status_raises():
    with pytest.raises(KeyError):
        get_top_customers({"o1": {"user_id": "u1", "total": 5}})
