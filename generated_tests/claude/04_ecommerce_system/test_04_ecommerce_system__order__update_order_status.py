import pytest
from order import update_order_status

VALID = ["placed", "confirmed", "packed", "shipped", "out_for_delivery", "delivered", "cancelled", "returned"]


@pytest.mark.parametrize("status", VALID)
def test_update_to_each_valid_status(status):
    orders = {"o1": {"status": "placed"}}
    assert update_order_status(orders, "o1", status) == (True, f"Status updated to {status}")
    assert orders["o1"]["status"] == status


def test_order_not_found():
    assert update_order_status({}, "o1", "shipped") == (False, "Order not found")


def test_invalid_status():
    orders = {"o1": {"status": "placed"}}
    assert update_order_status(orders, "o1", "teleported") == (False, "Invalid status")
    assert orders["o1"]["status"] == "placed"


def test_status_case_sensitive():
    orders = {"o1": {"status": "placed"}}
    assert update_order_status(orders, "o1", "Shipped") == (False, "Invalid status")


def test_empty_and_none_status_invalid():
    orders = {"o1": {"status": "placed"}}
    assert update_order_status(orders, "o1", "") == (False, "Invalid status")
    assert update_order_status(orders, "o1", None) == (False, "Invalid status")


def test_cannot_update_cancelled_order():
    orders = {"o1": {"status": "cancelled"}}
    assert update_order_status(orders, "o1", "placed") == (False, "Cannot update cancelled order")
    assert orders["o1"]["status"] == "cancelled"


def test_not_found_checked_before_status_validity():
    assert update_order_status({}, "o1", "bogus") == (False, "Order not found")


def test_invalid_status_checked_before_cancelled():
    orders = {"o1": {"status": "cancelled"}}
    assert update_order_status(orders, "o1", "bogus") == (False, "Invalid status")


def test_backwards_transition_allowed():
    orders = {"o1": {"status": "delivered"}}
    assert update_order_status(orders, "o1", "placed")[0] is True


def test_same_status_update():
    orders = {"o1": {"status": "shipped"}}
    assert update_order_status(orders, "o1", "shipped") == (True, "Status updated to shipped")


def test_missing_status_key_raises():
    with pytest.raises(KeyError):
        update_order_status({"o1": {}}, "o1", "shipped")
