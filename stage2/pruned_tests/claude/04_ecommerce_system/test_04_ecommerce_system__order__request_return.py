import pytest
from order import request_return


def test_return_delivered_order():
    orders = {"o1": {"status": "delivered"}}
    assert request_return(orders, "o1", "Damaged") == (True, "Return requested")
    assert orders["o1"]["status"] == "return_requested"
    assert orders["o1"]["return_reason"] == "Damaged"


def test_order_not_found():
    assert request_return({}, "o1", "x") == (False, "Order not found")


@pytest.mark.parametrize("status", ["placed", "confirmed", "packed", "shipped", "cancelled", "returned"])
def test_non_delivered_cannot_be_returned(status):
    orders = {"o1": {"status": status}}
    assert request_return(orders, "o1", "x") == (False, "Can only return delivered orders")
    assert orders["o1"]["status"] == status
    assert "return_reason" not in orders["o1"]


def test_second_return_request_fails():
    orders = {"o1": {"status": "delivered"}}
    request_return(orders, "o1", "first")
    assert request_return(orders, "o1", "second") == (False, "Can only return delivered orders")
    assert orders["o1"]["return_reason"] == "first"


def test_empty_reason_accepted():
    orders = {"o1": {"status": "delivered"}}
    assert request_return(orders, "o1", "")[0] is True
    assert orders["o1"]["return_reason"] == ""


def test_none_reason_stored():
    orders = {"o1": {"status": "delivered"}}
    request_return(orders, "o1", None)
    assert orders["o1"]["return_reason"] is None


def test_missing_status_raises():
    with pytest.raises(KeyError):
        request_return({"o1": {}}, "o1", "x")
