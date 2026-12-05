import pytest
from lab import mark_order_complete


def test_mark_complete_success():
    orders = {"L1": {"status": "pending", "results": {"CBC": {"value": 5}}}}
    assert mark_order_complete(orders, "L1") == (True, "Order marked complete")
    assert orders["L1"]["status"] == "completed"


def test_mark_complete_already_completed():
    orders = {"L1": {"status": "completed", "results": {"CBC": {}}}}
    assert mark_order_complete(orders, "L1") == (True, "Order marked complete")
    assert orders["L1"]["status"] == "completed"


def test_mark_complete_cancelled_order_with_results():
    orders = {"L1": {"status": "cancelled", "results": {"CBC": {}}}}
    assert mark_order_complete(orders, "L1")[0] is True
    assert orders["L1"]["status"] == "completed"


def test_mark_complete_no_results():
    orders = {"L1": {"status": "pending", "results": {}}}
    assert mark_order_complete(orders, "L1") == (False, "No results recorded yet")
    assert orders["L1"]["status"] == "pending"


def test_mark_complete_none_results():
    orders = {"L1": {"status": "pending", "results": None}}
    assert mark_order_complete(orders, "L1") == (False, "No results recorded yet")


def test_mark_complete_order_not_found():
    orders = {"L1": {"status": "pending", "results": {"A": 1}}}
    assert mark_order_complete(orders, "L2") == (False, "Order not found")


def test_mark_complete_empty_orders():
    assert mark_order_complete({}, "L1") == (False, "Order not found")


def test_other_orders_untouched():
    orders = {
        "L1": {"status": "pending", "results": {"A": 1}},
        "L2": {"status": "pending", "results": {"A": 1}},
    }
    mark_order_complete(orders, "L1")
    assert orders["L2"]["status"] == "pending"


def test_missing_results_key_raises():
    with pytest.raises(KeyError):
        mark_order_complete({"L1": {"status": "pending"}}, "L1")
