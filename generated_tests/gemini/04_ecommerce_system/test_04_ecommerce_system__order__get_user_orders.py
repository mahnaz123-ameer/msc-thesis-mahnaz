import pytest

from order import get_user_orders


def test_get_user_orders_single_match():
    orders = {
        "o1": {"user_id": "u1", "total": 50.0},
        "o2": {"user_id": "u2", "total": 25.0},
    }
    result = get_user_orders(orders, "u1")
    assert result == {"o1": {"user_id": "u1", "total": 50.0}}


def test_get_user_orders_multiple_matches():
    orders = {
        "o1": {"user_id": "u1", "total": 50.0},
        "o2": {"user_id": "u2", "total": 25.0},
        "o3": {"user_id": "u1", "total": 100.0},
    }
    result = get_user_orders(orders, "u1")
    assert result == {
        "o1": {"user_id": "u1", "total": 50.0},
        "o3": {"user_id": "u1", "total": 100.0},
    }


def test_get_user_orders_all_match():
    orders = {
        "o1": {"user_id": "u1", "status": "paid"},
        "o2": {"user_id": "u1", "status": "shipped"},
    }
    result = get_user_orders(orders, "u1")
    assert result == orders
    assert result is not orders


def test_get_user_orders_integer_ids():
    orders = {
        1: {"user_id": 101, "total": 10},
        2: {"user_id": 102, "total": 20},
        3: {"user_id": 101, "total": 30},
    }
    result = get_user_orders(orders, 101)
    assert result == {
        1: {"user_id": 101, "total": 10},
        3: {"user_id": 101, "total": 30},
    }


def test_get_user_orders_does_not_mutate_input():
    orders = {
        "o1": {"user_id": "u1", "total": 50.0},
        "o2": {"user_id": "u2", "total": 25.0},
    }
    snapshot = {k: dict(v) for k, v in orders.items()}
    get_user_orders(orders, "u1")
    assert orders == snapshot


def test_get_user_orders_empty_orders():
    assert get_user_orders({}, "u1") == {}


def test_get_user_orders_no_matching_user():
    orders = {
        "o1": {"user_id": "u1", "total": 50.0},
        "o2": {"user_id": "u2", "total": 25.0},
    }
    assert get_user_orders(orders, "u999") == {}


def test_get_user_orders_none_user_id():
    orders = {
        "o1": {"user_id": None, "total": 0.0},
        "o2": {"user_id": "u1", "total": 10.0},
    }
    assert get_user_orders(orders, None) == {"o1": {"user_id": None, "total": 0.0}}


def test_get_user_orders_empty_string_user_id():
    orders = {
        "o1": {"user_id": "", "total": 15.0},
        "o2": {"user_id": "u1", "total": 20.0},
    }
    assert get_user_orders(orders, "") == {"o1": {"user_id": "", "total": 15.0}}


def test_get_user_orders_type_mismatch_no_match():
    orders = {
        "o1": {"user_id": "1", "total": 10.0},
    }
    assert get_user_orders(orders, 1) == {}


def test_get_user_orders_none_orders_raises():
    with pytest.raises(AttributeError):
        get_user_orders(None, "u1")


def test_get_user_orders_non_mapping_orders_raises():
    with pytest.raises(AttributeError):
        get_user_orders([{"user_id": "u1"}], "u1")


def test_get_user_orders_missing_user_id_key_raises():
    orders = {
        "o1": {"total": 50.0},
    }
    with pytest.raises(KeyError):
        get_user_orders(orders, "u1")


def test_get_user_orders_non_subscriptable_order_value_raises():
    orders = {
        "o1": None,
    }
    with pytest.raises(TypeError):
        get_user_orders(orders, "u1")
