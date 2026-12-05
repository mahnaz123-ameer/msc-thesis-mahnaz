import pytest
from lab import get_pending_orders


def test_returns_only_pending():
    orders = {
        "L1": {"status": "pending"},
        "L2": {"status": "completed"},
        "L3": {"status": "pending"},
        "L4": {"status": "cancelled"},
    }
    assert set(get_pending_orders(orders)) == {"L1", "L3"}


def test_all_pending():
    orders = {"L1": {"status": "pending"}, "L2": {"status": "pending"}}
    assert get_pending_orders(orders) == orders


def test_none_pending():
    orders = {"L1": {"status": "completed"}}
    assert get_pending_orders(orders) == {}


def test_empty_orders():
    assert get_pending_orders({}) == {}


def test_status_case_sensitive():
    orders = {"L1": {"status": "Pending"}, "L2": {"status": "PENDING"}}
    assert get_pending_orders(orders) == {}


def test_returns_new_dict():
    orders = {"L1": {"status": "pending"}}
    result = get_pending_orders(orders)
    assert result is not orders
    assert result["L1"] is orders["L1"]


def test_missing_status_raises():
    with pytest.raises(KeyError):
        get_pending_orders({"L1": {}})


def test_none_input_raises():
    with pytest.raises(AttributeError):
        get_pending_orders(None)
