import pytest
from lab import cancel_lab_order


def test_cancel_pending_order_success():
    orders = {
        "L001": {"patient_id": "P1", "status": "pending"},
        "L002": {"patient_id": "P2", "status": "pending"},
    }
    ok, msg = cancel_lab_order(orders, "L001")
    assert (ok, msg) == (True, "Order cancelled")
    assert orders["L001"]["status"] == "cancelled"
    assert orders["L002"]["status"] == "pending"


def test_cancel_pending_order_with_reason():
    orders = {"L001": {"status": "pending"}}
    ok, msg = cancel_lab_order(orders, "L001", reason="Patient discharged")
    assert (ok, msg) == (True, "Order cancelled")
    assert orders["L001"]["status"] == "cancelled"


def test_cancel_already_cancelled_order():
    orders = {"L001": {"status": "cancelled"}}
    ok, msg = cancel_lab_order(orders, "L001")
    assert (ok, msg) == (True, "Order cancelled")
    assert orders["L001"]["status"] == "cancelled"


def test_cancel_in_progress_order():
    orders = {"L001": {"status": "in_progress"}}
    ok, msg = cancel_lab_order(orders, "L001")
    assert (ok, msg) == (True, "Order cancelled")
    assert orders["L001"]["status"] == "cancelled"


def test_cancel_completed_order_fails():
    orders = {"L001": {"status": "completed"}}
    ok, msg = cancel_lab_order(orders, "L001")
    assert (ok, msg) == (False, "Cannot cancel completed order")
    assert orders["L001"]["status"] == "completed"


def test_cancel_nonexistent_order_fails():
    orders = {"L001": {"status": "pending"}}
    assert cancel_lab_order(orders, "L999") == (False, "Order not found")
    assert cancel_lab_order({}, "L001") == (False, "Order not found")


def test_missing_status_key_raises_key_error():
    orders = {"L001": {}}
    with pytest.raises(KeyError):
        cancel_lab_order(orders, "L001")


def test_none_lab_orders_raises_type_error():
    with pytest.raises(TypeError):
        cancel_lab_order(None, "L001")
