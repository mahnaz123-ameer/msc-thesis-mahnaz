import pytest
from ride import assign_driver


def test_assign_driver_normal():
    rides = {"R1": {"status": "requested", "driver_id": None}}
    ok, msg = assign_driver(rides, "R1", "D1")
    assert ok is True
    assert msg == "Driver assigned"
    assert rides["R1"]["driver_id"] == "D1"
    assert rides["R1"]["status"] == "accepted"


def test_assign_driver_not_found():
    ok, msg = assign_driver({}, "R1", "D1")
    assert ok is False
    assert msg == "Ride not found"


@pytest.mark.parametrize("status", ["accepted", "in_progress", "completed", "cancelled"])
def test_assign_driver_invalid_status(status):
    rides = {"R1": {"status": status, "driver_id": "D0"}}
    ok, msg = assign_driver(rides, "R1", "D1")
    assert ok is False
    assert msg == "Ride not available for assignment"
    assert rides["R1"]["driver_id"] == "D0"
