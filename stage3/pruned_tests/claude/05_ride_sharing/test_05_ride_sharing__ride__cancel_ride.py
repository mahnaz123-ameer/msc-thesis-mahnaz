import pytest
from ride import cancel_ride


def make_rides(status="requested"):
    return {"r1": {"rider_id": "u1", "driver_id": "d1", "status": status}}


def test_cancel_requested_ride():
    rides = make_rides("requested")
    assert cancel_ride(rides, "r1", "rider", "changed mind") == (True, "Ride cancelled")
    assert rides["r1"]["status"] == "cancelled"
    assert rides["r1"]["cancelled_by"] == "rider"
    assert rides["r1"]["cancel_reason"] == "changed mind"


def test_cancel_accepted_ride():
    rides = make_rides("accepted")
    ok, msg = cancel_ride(rides, "r1", "driver")
    assert ok is True
    assert msg == "Ride cancelled"
    assert rides["r1"]["status"] == "cancelled"


def test_cancel_in_progress_ride():
    rides = make_rides("in_progress")
    ok, _ = cancel_ride(rides, "r1", "driver")
    assert ok is True
    assert rides["r1"]["status"] == "cancelled"


def test_default_reason_is_empty_string():
    rides = make_rides()
    cancel_ride(rides, "r1", "rider")
    assert rides["r1"]["cancel_reason"] == ""


def test_ride_not_found():
    rides = make_rides()
    assert cancel_ride(rides, "missing", "rider") == (False, "Ride not found")
    assert rides["r1"]["status"] == "requested"


def test_empty_rides_not_found():
    assert cancel_ride({}, "r1", "rider") == (False, "Ride not found")


def test_cannot_cancel_completed_ride():
    rides = make_rides("completed")
    assert cancel_ride(rides, "r1", "rider") == (False, "Cannot cancel this ride")
    assert rides["r1"]["status"] == "completed"
    assert "cancelled_by" not in rides["r1"]


def test_cannot_cancel_already_cancelled_ride():
    rides = make_rides("cancelled")
    assert cancel_ride(rides, "r1", "driver") == (False, "Cannot cancel this ride")
    assert "cancelled_by" not in rides["r1"]


def test_cancel_twice_second_fails():
    rides = make_rides()
    assert cancel_ride(rides, "r1", "rider")[0] is True
    assert cancel_ride(rides, "r1", "driver") == (False, "Cannot cancel this ride")
    assert rides["r1"]["cancelled_by"] == "rider"


def test_only_target_ride_modified():
    rides = {
        "r1": {"status": "requested"},
        "r2": {"status": "requested"},
    }
    cancel_ride(rides, "r1", "rider")
    assert rides["r2"]["status"] == "requested"


def test_none_rides_raises():
    with pytest.raises(TypeError):
        cancel_ride(None, "r1", "rider")


def test_ride_missing_status_raises():
    rides = {"r1": {}}
    with pytest.raises(KeyError):
        cancel_ride(rides, "r1", "rider")
