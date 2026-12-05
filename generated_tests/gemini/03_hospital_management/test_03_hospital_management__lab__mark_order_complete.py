import pytest
from lab import mark_order_complete


def test_mark_order_complete_success():
    orders = {
        "ORD1": {
            "tests": ["CBC"],
            "results": {"CBC": {"value": 12.0}},
            "status": "pending",
        }
    }
    ok, msg = mark_order_complete(orders, "ORD1")
    assert ok is True
    assert msg == "Order marked complete"
    assert orders["ORD1"]["status"] == "completed"


def test_mark_order_complete_multiple_results():
    orders = {
        "ORD1": {
            "tests": ["CBC", "BMP"],
            "results": {"CBC": {"value": 12.0}, "BMP": {"value": 140.0}},
            "status": "in_progress",
        }
    }
    ok, msg = mark_order_complete(orders, "ORD1")
    assert ok is True
    assert msg == "Order marked complete"
    assert orders["ORD1"]["status"] == "completed"


def test_mark_order_complete_order_not_found():
    orders = {"ORD1": {"results": {"CBC": {"value": 12.0}}, "status": "pending"}}
    ok, msg = mark_order_complete(orders, "ORD999")
    assert ok is False
    assert msg == "Order not found"


def test_mark_order_complete_empty_orders():
    orders = {}
    ok, msg = mark_order_complete(orders, "ORD1")
    assert ok is False
    assert msg == "Order not found"


def test_mark_order_complete_no_results_empty_dict():
    orders = {"ORD1": {"tests": ["CBC"], "results": {}, "status": "pending"}}
    ok, msg = mark_order_complete(orders, "ORD1")
    assert ok is False
    assert msg == "No results recorded yet"
    assert orders["ORD1"]["status"] == "pending"


def test_mark_order_complete_no_results_none():
    orders = {"ORD1": {"tests": ["CBC"], "results": None, "status": "pending"}}
    ok, msg = mark_order_complete(orders, "ORD1")
    assert ok is False
    assert msg == "No results recorded yet"
    assert orders["ORD1"]["status"] == "pending"


def test_mark_order_complete_none_order_id():
    orders = {"ORD1": {"results": {"CBC": {"value": 12.0}}, "status": "pending"}}
    ok, msg = mark_order_complete(orders, None)
    assert ok is False
    assert msg == "Order not found"
