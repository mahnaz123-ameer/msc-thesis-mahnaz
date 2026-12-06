import pytest
from order import cancel_order


def test_cancel_pending_order_default_reason():
    orders = {
        "ORD-1": {"status": "pending", "total": 99.99},
    }
    success, message = cancel_order(orders, "ORD-1")

    assert success is True
    assert message == "Order cancelled"
    assert orders["ORD-1"]["status"] == "cancelled"
    assert orders["ORD-1"]["cancellation_reason"] == "Customer request"
    assert orders["ORD-1"]["total"] == 99.99


def test_cancel_processing_order_custom_reason():
    orders = {
        "ORD-2": {"status": "processing", "items": ["book"]},
    }
    success, message = cancel_order(orders, "ORD-2", reason="Out of stock")

    assert success is True
    assert message == "Order cancelled"
    assert orders["ORD-2"]["status"] == "cancelled"
    assert orders["ORD-2"]["cancellation_reason"] == "Out of stock"
    assert orders["ORD-2"]["items"] == ["book"]


def test_cancel_order_does_not_affect_other_orders():
    orders = {
        "ORD-1": {"status": "pending"},
        "ORD-2": {"status": "confirmed"},
    }
    success, message = cancel_order(orders, "ORD-1", reason="Changed mind")

    assert (success, message) == (True, "Order cancelled")
    assert orders["ORD-1"]["status"] == "cancelled"
    assert orders["ORD-2"] == {"status": "confirmed"}


def test_cancel_order_not_found_in_empty_orders():
    orders = {}
    success, message = cancel_order(orders, "ORD-404")

    assert (success, message) == (False, "Order not found")
    assert orders == {}


def test_cancel_order_not_found_in_non_empty_orders():
    orders = {"ORD-1": {"status": "pending"}}
    success, message = cancel_order(orders, "ORD-999")

    assert (success, message) == (False, "Order not found")
    assert orders == {"ORD-1": {"status": "pending"}}


def test_cancel_shipped_order_fails():
    orders = {"ORD-3": {"status": "shipped"}}
    success, message = cancel_order(orders, "ORD-3")

    assert (success, message) == (False, "Cannot cancel shipped or delivered order")
    assert orders["ORD-3"]["status"] == "shipped"
    assert "cancellation_reason" not in orders["ORD-3"]


def test_cancel_delivered_order_fails():
    orders = {"ORD-4": {"status": "delivered"}}
    success, message = cancel_order(orders, "ORD-4")

    assert (success, message) == (False, "Cannot cancel shipped or delivered order")
    assert orders["ORD-4"]["status"] == "delivered"
    assert "cancellation_reason" not in orders["ORD-4"]


def test_cancel_already_cancelled_order_fails():
    orders = {
        "ORD-5": {"status": "cancelled", "cancellation_reason": "Duplicate order"}
    }
    success, message = cancel_order(orders, "ORD-5", reason="New reason")

    assert (success, message) == (False, "Order already cancelled")
    assert orders["ORD-5"]["status"] == "cancelled"
    assert orders["ORD-5"]["cancellation_reason"] == "Duplicate order"


def test_cancel_order_twice_returns_already_cancelled():
    orders = {"ORD-6": {"status": "pending"}}

    first = cancel_order(orders, "ORD-6", reason="First reason")
    second = cancel_order(orders, "ORD-6", reason="Second reason")

    assert first == (True, "Order cancelled")
    assert second == (False, "Order already cancelled")
    assert orders["ORD-6"]["cancellation_reason"] == "First reason"


def test_cancel_order_with_integer_id():
    orders = {101: {"status": "pending"}}
    success, message = cancel_order(orders, 101)

    assert (success, message) == (True, "Order cancelled")
    assert orders[101]["status"] == "cancelled"


@pytest.mark.parametrize("reason", ["", None])
def test_cancel_order_with_empty_or_none_reason(reason):
    orders = {"ORD-7": {"status": "pending"}}
    success, message = cancel_order(orders, "ORD-7", reason=reason)

    assert (success, message) == (True, "Order cancelled")
    assert orders["ORD-7"]["status"] == "cancelled"
    assert orders["ORD-7"]["cancellation_reason"] == reason


def test_cancel_order_status_comparison_is_case_sensitive():
    orders = {"ORD-8": {"status": "SHIPPED"}}
    success, message = cancel_order(orders, "ORD-8")

    assert (success, message) == (True, "Order cancelled")
    assert orders["ORD-8"]["status"] == "cancelled"


def test_cancel_order_invalid_orders_none_raises_type_error():
    with pytest.raises(TypeError):
        cancel_order(None, "ORD-1")


def test_cancel_order_invalid_orders_non_iterable_raises_type_error():
    with pytest.raises(TypeError):
        cancel_order(123, "ORD-1")


def test_cancel_order_missing_status_key_raises_key_error():
    orders = {"ORD-9": {"total": 50.0}}
    with pytest.raises(KeyError):
        cancel_order(orders, "ORD-9")


def test_cancel_order_none_order_entry_raises_type_error():
    orders = {"ORD-10": None}
    with pytest.raises(TypeError):
        cancel_order(orders, "ORD-10")


def test_cancel_order_unhashable_order_id_raises_type_error():
    orders = {"ORD-11": {"status": "pending"}}
    with pytest.raises(TypeError):
        cancel_order(orders, ["ORD-11"])
