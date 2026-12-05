import pytest

from delivery import update_delivery_status


@pytest.mark.parametrize(
    "new_status",
    [
        "dispatched",
        "in_transit",
        "out_for_delivery",
        "delivered",
        "failed",
        "returned",
    ],
)
def test_update_delivery_status_all_valid_statuses(new_status):
    deliveries = {"DEL-1": {"status": "pending", "current_location": "Warehouse"}}

    success, message = update_delivery_status(deliveries, "DEL-1", new_status, "Hub A")

    assert success is True
    assert message == f"Status: {new_status}"
    assert deliveries["DEL-1"]["status"] == new_status
    assert deliveries["DEL-1"]["current_location"] == "Hub A"


def test_update_delivery_status_default_location_overwrites_existing():
    deliveries = {"DEL-1": {"status": "dispatched", "current_location": "Hub A"}}

    success, message = update_delivery_status(deliveries, "DEL-1", "in_transit")

    assert success is True
    assert message == "Status: in_transit"
    assert deliveries["DEL-1"]["status"] == "in_transit"
    assert deliveries["DEL-1"]["current_location"] == ""


def test_update_delivery_status_preserves_other_fields_and_deliveries():
    deliveries = {
        "DEL-1": {
            "status": "dispatched",
            "current_location": "Origin",
            "carrier": "FastShip",
        },
        "DEL-2": {"status": "delivered", "current_location": "Customer"},
    }

    success, message = update_delivery_status(
        deliveries, "DEL-1", "out_for_delivery", "Local Depot"
    )

    assert success is True
    assert message == "Status: out_for_delivery"
    assert deliveries["DEL-1"]["carrier"] == "FastShip"
    assert deliveries["DEL-2"] == {
        "status": "delivered",
        "current_location": "Customer",
    }


def test_update_delivery_status_creates_missing_keys_in_delivery_record():
    deliveries = {"DEL-1": {}}

    success, message = update_delivery_status(
        deliveries, "DEL-1", "delivered", "Front Porch"
    )

    assert success is True
    assert message == "Status: delivered"
    assert deliveries["DEL-1"] == {
        "status": "delivered",
        "current_location": "Front Porch",
    }


def test_update_delivery_status_repeated_updates():
    deliveries = {"DEL-1": {"status": "pending", "current_location": ""}}

    first = update_delivery_status(deliveries, "DEL-1", "dispatched", "Warehouse")
    second = update_delivery_status(deliveries, "DEL-1", "delivered", "Doorstep")

    assert first == (True, "Status: dispatched")
    assert second == (True, "Status: delivered")
    assert deliveries["DEL-1"] == {
        "status": "delivered",
        "current_location": "Doorstep",
    }


def test_update_delivery_status_falsy_valid_delivery_ids():
    deliveries = {
        0: {"status": "pending", "current_location": ""},
        "": {"status": "pending", "current_location": ""},
    }

    res_zero = update_delivery_status(deliveries, 0, "in_transit", "Stop 1")
    res_empty = update_delivery_status(deliveries, "", "failed", "Stop 2")

    assert res_zero == (True, "Status: in_transit")
    assert res_empty == (True, "Status: failed")
    assert deliveries[0]["current_location"] == "Stop 1"
    assert deliveries[""]["current_location"] == "Stop 2"


def test_update_delivery_status_unicode_and_whitespace_location():
    deliveries = {"DEL-1": {"status": "dispatched", "current_location": ""}}

    success, message = update_delivery_status(
        deliveries, "DEL-1", "in_transit", "  Zürich Hub #3  "
    )

    assert success is True
    assert message == "Status: in_transit"
    assert deliveries["DEL-1"]["current_location"] == "  Zürich Hub #3  "


def test_update_delivery_status_empty_deliveries_dict():
    deliveries = {}

    success, message = update_delivery_status(deliveries, "DEL-1", "dispatched", "Hub")

    assert success is False
    assert message == "Delivery not found"
    assert deliveries == {}


def test_update_delivery_status_unknown_delivery_id_does_not_mutate():
    deliveries = {"DEL-1": {"status": "dispatched", "current_location": "Hub A"}}

    success, message = update_delivery_status(deliveries, "DEL-999", "delivered", "Home")

    assert success is False
    assert message == "Delivery not found"
    assert deliveries == {
        "DEL-1": {"status": "dispatched", "current_location": "Hub A"}
    }


def test_update_delivery_status_id_type_mismatch():
    deliveries = {"1": {"status": "dispatched", "current_location": "Hub A"}}

    success, message = update_delivery_status(deliveries, 1, "delivered", "Home")

    assert success is False
    assert message == "Delivery not found"


@pytest.mark.parametrize(
    "invalid_status",
    [
        "",
        "pending",
        "cancelled",
        "Delivered",
        "IN_TRANSIT",
        " delivered",
        "delivered ",
        None,
        123,
    ],
)
def test_update_delivery_status_invalid_status_does_not_mutate(invalid_status):
    deliveries = {"DEL-1": {"status": "dispatched", "current_location": "Hub A"}}

    success, message = update_delivery_status(
        deliveries, "DEL-1", invalid_status, "Hub B"
    )

    assert success is False
    assert message == "Invalid status"
    assert deliveries["DEL-1"] == {
        "status": "dispatched",
        "current_location": "Hub A",
    }


def test_update_delivery_status_missing_id_takes_precedence_over_invalid_status():
    deliveries = {"DEL-1": {"status": "dispatched", "current_location": "Hub A"}}

    success, message = update_delivery_status(
        deliveries, "DEL-MISSING", "not_a_status", "Anywhere"
    )

    assert success is False
    assert message == "Delivery not found"


def test_update_delivery_status_none_deliveries_raises_type_error():
    with pytest.raises(TypeError):
        update_delivery_status(None, "DEL-1", "dispatched")


def test_update_delivery_status_unhashable_delivery_id_raises_type_error():
    deliveries = {"DEL-1": {"status": "dispatched", "current_location": ""}}

    with pytest.raises(TypeError):
        update_delivery_status(deliveries, ["DEL-1"], "dispatched")


def test_update_delivery_status_non_dict_entry_raises_type_error():
    deliveries = {"DEL-1": None}

    with pytest.raises(TypeError):
        update_delivery_status(deliveries, "DEL-1", "dispatched", "Hub A")
