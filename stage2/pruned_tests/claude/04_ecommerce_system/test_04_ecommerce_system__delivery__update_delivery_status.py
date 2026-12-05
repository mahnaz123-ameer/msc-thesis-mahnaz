import pytest
from delivery import update_delivery_status


@pytest.mark.parametrize("status", ["dispatched", "in_transit", "out_for_delivery", "delivered", "failed", "returned"])
def test_all_valid_statuses(status):
    deliveries = {"D1": {"status": "pending"}}
    ok, msg = update_delivery_status(deliveries, "D1", status, "Hub")
    assert ok is True
    assert msg == f"Status: {status}"
    assert deliveries["D1"]["status"] == status
    assert deliveries["D1"]["current_location"] == "Hub"


def test_default_location_empty():
    deliveries = {"D1": {"status": "dispatched", "current_location": "Old"}}
    update_delivery_status(deliveries, "D1", "in_transit")
    assert deliveries["D1"]["current_location"] == ""


def test_delivery_not_found():
    deliveries = {}
    assert update_delivery_status(deliveries, "D1", "delivered") == (False, "Delivery not found")


def test_invalid_status():
    deliveries = {"D1": {"status": "dispatched"}}
    assert update_delivery_status(deliveries, "D1", "lost") == (False, "Invalid status")
    assert deliveries["D1"] == {"status": "dispatched"}


def test_status_case_sensitive():
    deliveries = {"D1": {"status": "dispatched"}}
    assert update_delivery_status(deliveries, "D1", "Delivered") == (False, "Invalid status")


def test_empty_status_invalid():
    deliveries = {"D1": {"status": "dispatched"}}
    assert update_delivery_status(deliveries, "D1", "") == (False, "Invalid status")


def test_not_found_checked_before_status():
    assert update_delivery_status({}, "X", "bogus") == (False, "Delivery not found")


def test_other_fields_preserved():
    deliveries = {"D1": {"status": "dispatched", "order_id": "O1"}}
    update_delivery_status(deliveries, "D1", "delivered", "Door")
    assert deliveries["D1"]["order_id"] == "O1"


def test_other_deliveries_untouched():
    deliveries = {"D1": {"status": "dispatched"}, "D2": {"status": "dispatched"}}
    update_delivery_status(deliveries, "D1", "delivered")
    assert deliveries["D2"] == {"status": "dispatched"}


def test_none_deliveries_raises():
    with pytest.raises(TypeError):
        update_delivery_status(None, "D1", "delivered")
