import pytest
from ride import assign_driver


def test_assign_success():
    rides = {"R1": {"status": "requested"}}
    assert assign_driver(rides, "R1", "D1") == (True, "Driver assigned")
    assert rides["R1"]["driver_id"] == "D1"
    assert rides["R1"]["status"] == "accepted"


def test_ride_not_found():
    assert assign_driver({}, "R1", "D1") == (False, "Ride not found")


@pytest.mark.parametrize("status", ["accepted", "in_progress", "completed", "cancelled", "REQUESTED", ""])
def test_not_available(status):
    rides = {"R1": {"status": status}}
    assert assign_driver(rides, "R1", "D1") == (False, "Ride not available for assignment")
    assert "driver_id" not in rides["R1"]
    assert rides["R1"]["status"] == status


def test_cannot_reassign():
    rides = {"R1": {"status": "requested"}}
    assign_driver(rides, "R1", "D1")
    assert assign_driver(rides, "R1", "D2") == (False, "Ride not available for assignment")
    assert rides["R1"]["driver_id"] == "D1"


def test_other_fields_preserved():
    rides = {"R1": {"status": "requested", "rider_id": "U1"}}
    assign_driver(rides, "R1", "D1")
    assert rides["R1"]["rider_id"] == "U1"


def test_other_rides_untouched():
    rides = {"R1": {"status": "requested"}, "R2": {"status": "requested"}}
    assign_driver(rides, "R1", "D1")
    assert rides["R2"] == {"status": "requested"}


def test_none_driver_id_still_assigns():
    rides = {"R1": {"status": "requested"}}
    ok, _ = assign_driver(rides, "R1", None)
    assert ok is True
    assert rides["R1"]["driver_id"] is None


def test_missing_status_raises():
    with pytest.raises(KeyError):
        assign_driver({"R1": {}}, "R1", "D1")


def test_none_rides_raises():
    with pytest.raises(TypeError):
        assign_driver(None, "R1", "D1")
