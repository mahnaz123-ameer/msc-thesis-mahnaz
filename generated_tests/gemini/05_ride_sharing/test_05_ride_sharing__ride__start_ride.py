import pytest
from ride import start_ride


def test_start_ride_normal():
    rides = {"R1": {"status": "accepted"}}
    ok, msg = start_ride(rides, "R1")
    assert ok is True
    assert msg == "Ride started"
    assert rides["R1"]["status"] == "in_progress"


def test_start_ride_not_found():
    ok, msg = start_ride({}, "R1")
    assert ok is False
    assert msg == "Ride not found"


@pytest.mark.parametrize("status", ["requested", "in_progress", "completed", "cancelled"])
def test_start_ride_invalid_status(status):
    rides = {"R1": {"status": status}}
    ok, msg = start_ride(rides, "R1")
    assert ok is False
    assert msg == "Cannot start ride in current state"
    assert rides["R1"]["status"] == status
