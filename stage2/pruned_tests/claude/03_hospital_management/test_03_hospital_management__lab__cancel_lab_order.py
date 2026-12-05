import pytest
from lab import cancel_lab_order


def _orders(status="pending"):
    return {"L1": {"patient_id": "P1", "status": status}}


def test_cancel_pending_order():
    orders = _orders()
    assert cancel_lab_order(orders, "L1") == (True, "Order cancelled")
    assert orders["L1"]["status"] == "cancelled"


def test_cancel_with_reason():
    orders = _orders()
    assert cancel_lab_order(orders, "L1", reason="Patient request") == (True, "Order cancelled")
    assert orders["L1"]["status"] == "cancelled"


def test_cancel_in_progress_order():
    orders = _orders("in_progress")
    assert cancel_lab_order(orders, "L1")[0] is True


def test_cancel_already_cancelled_order():
    orders = _orders("cancelled")
    assert cancel_lab_order(orders, "L1") == (True, "Order cancelled")
    assert orders["L1"]["status"] == "cancelled"


def test_cancel_completed_order_fails():
    orders = _orders("completed")
    assert cancel_lab_order(orders, "L1") == (False, "Cannot cancel completed order")
    assert orders["L1"]["status"] == "completed"


def test_cancel_missing_order():
    orders = _orders()
    assert cancel_lab_order(orders, "L2") == (False, "Order not found")
    assert orders["L1"]["status"] == "pending"


def test_cancel_empty_orders():
    assert cancel_lab_order({}, "L1") == (False, "Order not found")


def test_cancel_does_not_affect_other_orders():
    orders = {"L1": {"status": "pending"}, "L2": {"status": "pending"}}
    cancel_lab_order(orders, "L1")
    assert orders["L2"]["status"] == "pending"


def test_cancel_order_without_status_raises():
    with pytest.raises(KeyError):
        cancel_lab_order({"L1": {}}, "L1")
