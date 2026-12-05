import pytest
from order import get_pending_orders


def test_returns_placed_confirmed_packed():
    orders = {
        "o1": {"status": "placed"},
        "o2": {"status": "confirmed"},
        "o3": {"status": "packed"},
        "o4": {"status": "shipped"},
        "o5": {"status": "delivered"},
        "o6": {"status": "cancelled"},
    }
    result = get_pending_orders(orders)
    assert set(result) == {"o1", "o2", "o3"}


def test_values_are_original_order_objects():
    orders = {"o1": {"status": "placed", "total": 5}}
    result = get_pending_orders(orders)
    assert result["o1"] is orders["o1"]


def test_no_pending_orders():
    orders = {"o1": {"status": "delivered"}, "o2": {"status": "out_for_delivery"}}
    assert get_pending_orders(orders) == {}


def test_empty_orders():
    assert get_pending_orders({}) == {}


def test_pending_string_itself_not_considered_pending():
    assert get_pending_orders({"o1": {"status": "pending"}}) == {}


def test_status_case_sensitive():
    assert get_pending_orders({"o1": {"status": "Placed"}}) == {}


def test_input_not_modified():
    orders = {"o1": {"status": "placed"}, "o2": {"status": "shipped"}}
    get_pending_orders(orders)
    assert len(orders) == 2


def test_missing_status_raises():
    with pytest.raises(KeyError):
        get_pending_orders({"o1": {}})
