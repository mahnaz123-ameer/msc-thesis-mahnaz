import pytest
from order import update_order_status


VALID_STATUSES = [
    "placed",
    "confirmed",
    "packed",
    "shipped",
    "out_for_delivery",
    "delivered",
    "cancelled",
    "returned",
]


@pytest.mark.parametrize("new_status", VALID_STATUSES)
def test_update_to_every_valid_status(new_status):
    orders = {"ORD-1": {"status": "placed", "total": 99.99}}

    success, message = update_order_status(orders, "ORD-1", new_status)

    assert success is True
    assert message == f"Status updated to {new_status}"
    assert orders["ORD-1"]["status"] == new_status
    assert orders["ORD-1"]["total"] == 99.99


def test_update_status_to_same_status():
    orders = {"ORD-1": {"status": "confirmed"}}

    success, message = update_order_status(orders, "ORD-1", "confirmed")

    assert success is True
    assert message == "Status updated to confirmed"
    assert orders["ORD-1"]["status"] == "confirmed"


def test_update_does_not_modify_other_orders():
    orders = {
        "ORD-1": {"status": "placed"},
        "ORD-2": {"status": "shipped"},
    }

    success, message = update_order_status(orders, "ORD-1", "packed")

    assert success is True
    assert message == "Status updated to packed"
    assert orders["ORD-1"]["status"] == "packed"
    assert orders["ORD-2"]["status"] == "shipped"


def test_update_non_cancelled_terminal_statuses():
    orders = {"ORD-1": {"status": "delivered"}}

    success, message = update_order_status(orders, "ORD-1", "returned")

    assert success is True
    assert message == "Status updated to returned"
    assert orders["ORD-1"]["status"] == "returned"


def test_update_with_integer_order_id():
    orders = {101: {"status": "placed"}}

    success, message = update_order_status(orders, 101, "confirmed")

    assert success is True
    assert message == "Status updated to confirmed"
    assert orders[101]["status"] == "confirmed"


def test_order_not_found_in_empty_orders():
    orders = {}

    success, message = update_order_status(orders, "ORD-1", "confirmed")

    assert success is False
    assert message == "Order not found"


def test_order_not_found_with_nonexistent_id():
    orders = {"ORD-1": {"status": "placed"}}

    success, message = update_order_status(orders, "ORD-999", "confirmed")

    assert success is False
    assert message == "Order not found"
    assert orders["ORD-1"]["status"] == "placed"


def test_order_not_found_checked_before_invalid_status():
    orders = {"ORD-1": {"status": "placed"}}

    success, message = update_order_status(orders, "ORD-999", "nonexistent_status")

    assert success is False
    assert message == "Order not found"


@pytest.mark.parametrize(
    "invalid_status",
    [
        "",
        "pending",
        "refunded",
        "PLACED",
        "Confirmed",
        " delivered ",
        None,
        123,
        ["placed"],
    ],
)
def test_invalid_status_rejected(invalid_status):
    orders = {"ORD-1": {"status": "placed"}}

    success, message = update_order_status(orders, "ORD-1", invalid_status)

    assert success is False
    assert message == "Invalid status"
    assert orders["ORD-1"]["status"] == "placed"


def test_cannot_update_cancelled_order():
    orders = {"ORD-1": {"status": "cancelled"}}

    success, message = update_order_status(orders, "ORD-1", "shipped")

    assert success is False
    assert message == "Cannot update cancelled order"
    assert orders["ORD-1"]["status"] == "cancelled"


def test_cannot_update_cancelled_order_even_to_cancelled():
    orders = {"ORD-1": {"status": "cancelled"}}

    success, message = update_order_status(orders, "ORD-1", "cancelled")

    assert success is False
    assert message == "Cannot update cancelled order"
    assert orders["ORD-1"]["status"] == "cancelled"


def test_invalid_status_checked_before_cancelled_order():
    orders = {"ORD-1": {"status": "cancelled"}}

    success, message = update_order_status(orders, "ORD-1", "invalid_status")

    assert success is False
    assert message == "Invalid status"
    assert orders["ORD-1"]["status"] == "cancelled"


def test_cancel_then_attempt_further_update():
    orders = {"ORD-1": {"status": "placed"}}

    first_success, first_msg = update_order_status(orders, "ORD-1", "cancelled")
    second_success, second_msg = update_order_status(orders, "ORD-1", "confirmed")

    assert first_success is True
    assert first_msg == "Status updated to cancelled"
    assert second_success is False
    assert second_msg == "Cannot update cancelled order"
    assert orders["ORD-1"]["status"] == "cancelled"


def test_missing_status_key_raises_key_error():
    orders = {"ORD-1": {}}

    with pytest.raises(KeyError):
        update_order_status(orders, "ORD-1", "confirmed")


def test_none_orders_raises_type_error():
    with pytest.raises(TypeError):
        update_order_status(None, "ORD-1", "confirmed")


def test_unhashable_order_id_raises_type_error():
    orders = {"ORD-1": {"status": "placed"}}

    with pytest.raises(TypeError):
        update_order_status(orders, ["ORD-1"], "confirmed")
