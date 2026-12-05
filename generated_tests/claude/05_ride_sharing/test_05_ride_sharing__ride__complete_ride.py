import pytest
from ride import complete_ride


def make_rides(status="in_progress"):
    return {"r1": {"rider_id": "u1", "driver_id": "d1", "status": status}}


def test_complete_in_progress_ride():
    rides = make_rides()
    assert complete_ride(rides, "r1", 12.5, 25.0) == (True, "Ride completed")
    assert rides["r1"]["status"] == "completed"
    assert rides["r1"]["distance_km"] == 12.5
    assert rides["r1"]["fare"] == 25.0


def test_complete_with_small_positive_values():
    rides = make_rides()
    ok, _ = complete_ride(rides, "r1", 0.01, 0.01)
    assert ok is True


def test_ride_not_found():
    assert complete_ride(make_rides(), "nope", 5, 10) == (False, "Ride not found")


def test_empty_rides():
    assert complete_ride({}, "r1", 5, 10) == (False, "Ride not found")


@pytest.mark.parametrize("status", ["requested", "accepted", "completed", "cancelled"])
def test_ride_not_in_progress(status):
    rides = make_rides(status)
    assert complete_ride(rides, "r1", 5, 10) == (False, "Ride not in progress")
    assert rides["r1"]["status"] == status
    assert "fare" not in rides["r1"]


def test_zero_distance_invalid():
    rides = make_rides()
    assert complete_ride(rides, "r1", 0, 10) == (False, "Invalid distance or fare")
    assert rides["r1"]["status"] == "in_progress"


def test_zero_fare_invalid():
    assert complete_ride(make_rides(), "r1", 5, 0) == (False, "Invalid distance or fare")


def test_negative_distance_invalid():
    assert complete_ride(make_rides(), "r1", -1, 10) == (False, "Invalid distance or fare")


def test_negative_fare_invalid():
    assert complete_ride(make_rides(), "r1", 5, -10) == (False, "Invalid distance or fare")


def test_not_found_checked_before_values():
    assert complete_ride({}, "r1", -1, -1) == (False, "Ride not found")


def test_status_checked_before_values():
    rides = make_rides("requested")
    assert complete_ride(rides, "r1", -1, -1) == (False, "Ride not in progress")


def test_complete_twice_second_fails():
    rides = make_rides()
    complete_ride(rides, "r1", 5, 10)
    assert complete_ride(rides, "r1", 6, 12) == (False, "Ride not in progress")
    assert rides["r1"]["fare"] == 10


def test_string_distance_raises():
    with pytest.raises(TypeError):
        complete_ride(make_rides(), "r1", "5", 10)


def test_none_fare_raises():
    with pytest.raises(TypeError):
        complete_ride(make_rides(), "r1", 5, None)
