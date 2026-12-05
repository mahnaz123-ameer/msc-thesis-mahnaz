import pytest
from ride import start_ride


def test_start_accepted_ride():
    rides = {"r1": {"status": "accepted"}}
    assert start_ride(rides, "r1") == (True, "Ride started")
    assert rides["r1"]["status"] == "in_progress"


def test_ride_not_found():
    assert start_ride({"r1": {"status": "accepted"}}, "r2") == (False, "Ride not found")


def test_empty_rides():
    assert start_ride({}, "r1") == (False, "Ride not found")


@pytest.mark.parametrize("status", ["requested", "in_progress", "completed", "cancelled"])
def test_cannot_start_in_wrong_state(status):
    rides = {"r1": {"status": status}}
    assert start_ride(rides, "r1") == (False, "Cannot start ride in current state")
    assert rides["r1"]["status"] == status


def test_start_twice_second_fails():
    rides = {"r1": {"status": "accepted"}}
    start_ride(rides, "r1")
    assert start_ride(rides, "r1") == (False, "Cannot start ride in current state")


def test_other_fields_preserved():
    rides = {"r1": {"status": "accepted", "driver_id": "d1", "fare": 0}}
    start_ride(rides, "r1")
    assert rides["r1"]["driver_id"] == "d1"
    assert rides["r1"]["fare"] == 0


def test_missing_status_raises():
    with pytest.raises(KeyError):
        start_ride({"r1": {}}, "r1")


def test_none_rides_raises():
    with pytest.raises(TypeError):
        start_ride(None, "r1")
