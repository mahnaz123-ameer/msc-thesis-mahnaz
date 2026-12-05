import pytest
from ride import cancel_ride


@pytest.mark.parametrize("status", ["requested", "accepted", "in_progress"])
def test_cancel_ride_valid_statuses(status):
    rides = {"R1": {"status": status}}
    ok, msg = cancel_ride(rides, "R1", "rider", "Changed mind")
    assert ok is True
    assert msg == "Ride cancelled"
    assert rides["R1"]["status"] == "cancelled"
    assert rides["R1"]["cancelled_by"] == "rider"
    assert rides["R1"]["cancel_reason"] == "Changed mind"


def test_cancel_ride_default_reason():
    rides = {"R1": {"status": "requested"}}
    ok, _ = cancel_ride(rides, "R1", "driver")
    assert ok is True
    assert rides["R1"]["cancel_reason"] == ""


def test_cancel_ride_not_found():
    ok, msg = cancel_ride({}, "R1", "rider")
    assert ok is False
    assert msg == "Ride not found"


@pytest.mark.parametrize("status", ["completed", "cancelled"])
def test_cancel_ride_terminal_status(status):
    rides = {"R1": {"status": status}}
    ok, msg = cancel_ride(rides, "R1", "rider")
    assert ok is False
    assert msg == "Cannot cancel this ride"
    assert rides["R1"]["status"] == status
