import pytest
from order import cancel_order


def test_cancel_pending_order_with_default_reason():
    orders = {"o1": {"status": "pending"}}
    assert cancel_order(orders, "o1") == (True, "Order cancelled")
    assert orders["o1"]["status"] == "cancelled"
    assert orders["o1"]["cancellation_reason"] == "Customer request"


def test_cancel_with_custom_reason():
    orders = {"o1": {"status": "confirmed"}}
    assert cancel_order(orders, "o1", reason="Out of stock") == (True, "Order cancelled")
    assert orders["o1"]["cancellation_reason"] == "Out of stock"


def test_cancel_processing_order():
    orders = {"o1": {"status": "processing"}}
    assert cancel_order(orders, "o1")[0] is True


def test_order_not_found():
    orders = {"o1": {"status": "pending"}}
    assert cancel_order(orders, "o2") == (False, "Order not found")


def test_empty_orders():
    assert cancel_order({}, "o1") == (False, "Order not found")


def test_cannot_cancel_shipped():
    orders = {"o1": {"status": "shipped"}}
    assert cancel_order(orders, "o1") == (False, "Cannot cancel shipped or delivered order")
    assert orders["o1"]["status"] == "shipped"
    assert "cancellation_reason" not in orders["o1"]


def test_cannot_cancel_delivered():
    orders = {"o1": {"status": "delivered"}}
    assert cancel_order(orders, "o1") == (False, "Cannot cancel shipped or delivered order")
    assert orders["o1"]["status"] == "delivered"


def test_already_cancelled():
    orders = {"o1": {"status": "cancelled", "cancellation_reason": "first"}}
    assert cancel_order(orders, "o1", reason="second") == (False, "Order already cancelled")
    assert orders["o1"]["cancellation_reason"] == "first"


def test_cancel_twice():
    orders = {"o1": {"status": "pending"}}
    cancel_order(orders, "o1")
    assert cancel_order(orders, "o1") == (False, "Order already cancelled")


def test_empty_reason_allowed():
    orders = {"o1": {"status": "pending"}}
    assert cancel_order(orders, "o1", reason="")[0] is True
    assert orders["o1"]["cancellation_reason"] == ""


def test_missing_status_raises():
    with pytest.raises(KeyError):
        cancel_order({"o1": {}}, "o1")
