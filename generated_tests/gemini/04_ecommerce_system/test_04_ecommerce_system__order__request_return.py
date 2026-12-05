import pytest
from order import request_return


def test_request_return_success():
    orders = {
        "ord_1": {"status": "delivered", "total": 50.0},
    }
    success, message = request_return(orders, "ord_1", "Damaged item")

    assert success is True
    assert message == "Return requested"
    assert orders["ord_1"]["status"] == "return_requested"
    assert orders["ord_1"]["return_reason"] == "Damaged item"
    assert orders["ord_1"]["total"] == 50.0


def test_request_return_preserves_other_orders():
    orders = {
        "ord_1": {"status": "delivered"},
        "ord_2": {"status": "shipped"},
    }
    success, message = request_return(orders, "ord_1", "Wrong size")

    assert (success, message) == (True, "Return requested")
    assert orders["ord_2"] == {"status": "shipped"}


def test_request_return_order_not_found():
    orders = {"ord_1": {"status": "delivered"}}
    success, message = request_return(orders, "ord_999", "Changed mind")

    assert success is False
    assert message == "Order not found"
    assert orders["ord_1"]["status"] == "delivered"
    assert "return_reason" not in orders["ord_1"]


def test_request_return_empty_orders():
    orders = {}
    success, message = request_return(orders, "ord_1", "Defective")

    assert (success, message) == (False, "Order not found")
    assert orders == {}


@pytest.mark.parametrize(
    "status",
    ["pending", "processing", "shipped", "cancelled", "return_requested", "returned", ""],
)
def test_request_return_non_delivered_status(status):
    orders = {"ord_1": {"status": status}}
    success, message = request_return(orders, "ord_1", "No longer needed")

    assert success is False
    assert message == "Can only return delivered orders"
    assert orders["ord_1"]["status"] == status
    assert "return_reason" not in orders["ord_1"]


def test_request_return_status_is_case_sensitive():
    orders = {"ord_1": {"status": "Delivered"}}
    success, message = request_return(orders, "ord_1", "Wrong color")

    assert (success, message) == (False, "Can only return delivered orders")
    assert orders["ord_1"]["status"] == "Delivered"


def test_request_return_duplicate_request_fails():
    orders = {"ord_1": {"status": "delivered"}}
    first_result = request_return(orders, "ord_1", "Broken")
    second_result = request_return(orders, "ord_1", "Still broken")

    assert first_result == (True, "Return requested")
    assert second_result == (False, "Can only return delivered orders")
    assert orders["ord_1"]["status"] == "return_requested"
    assert orders["ord_1"]["return_reason"] == "Broken"


def test_request_return_empty_and_none_reason():
    orders = {
        "ord_1": {"status": "delivered"},
        "ord_2": {"status": "delivered"},
    }
    res1 = request_return(orders, "ord_1", "")
    res2 = request_return(orders, "ord_2", None)

    assert res1 == (True, "Return requested")
    assert orders["ord_1"]["return_reason"] == ""
    assert res2 == (True, "Return requested")
    assert orders["ord_2"]["return_reason"] is None


def test_request_return_numeric_and_zero_order_id():
    orders = {0: {"status": "delivered"}}
    success, message = request_return(orders, 0, "Missing parts")

    assert (success, message) == (True, "Return requested")
    assert orders[0]["status"] == "return_requested"
    assert orders[0]["return_reason"] == "Missing parts"


def test_request_return_none_order_id_not_found():
    orders = {"ord_1": {"status": "delivered"}}
    success, message = request_return(orders, None, "Reason")

    assert (success, message) == (False, "Order not found")


def test_request_return_missing_status_key_raises_key_error():
    orders = {"ord_1": {"total": 25.0}}
    with pytest.raises(KeyError):
        request_return(orders, "ord_1", "Damaged")


def test_request_return_invalid_orders_container_raises_type_error():
    with pytest.raises(TypeError):
        request_return(None, "ord_1", "Damaged")


def test_request_return_unhashable_order_id_raises_type_error():
    orders = {"ord_1": {"status": "delivered"}}
    with pytest.raises(TypeError):
        request_return(orders, ["ord_1"], "Damaged")
