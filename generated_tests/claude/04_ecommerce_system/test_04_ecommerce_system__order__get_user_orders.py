import pytest
from order import get_user_orders


@pytest.fixture
def orders():
    return {
        "o1": {"user_id": "u1", "total": 10},
        "o2": {"user_id": "u2", "total": 20},
        "o3": {"user_id": "u1", "total": 30},
    }


def test_returns_orders_for_user(orders):
    result = get_user_orders(orders, "u1")
    assert result == {"o1": orders["o1"], "o3": orders["o3"]}


def test_single_order_user(orders):
    assert list(get_user_orders(orders, "u2")) == ["o2"]


def test_unknown_user_returns_empty(orders):
    assert get_user_orders(orders, "u99") == {}


def test_empty_orders():
    assert get_user_orders({}, "u1") == {}


def test_user_id_type_matters():
    orders = {"o1": {"user_id": 1}}
    assert get_user_orders(orders, "1") == {}
    assert get_user_orders(orders, 1) == {"o1": {"user_id": 1}}


def test_none_user_id(orders):
    assert get_user_orders(orders, None) == {}


def test_missing_user_id_raises():
    with pytest.raises(KeyError):
        get_user_orders({"o1": {"total": 5}}, "u1")
