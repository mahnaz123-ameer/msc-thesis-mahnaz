import pytest
from ride import complete_ride


def test_complete_ride_normal():
    rides = {"R1": {"status": "in_progress", "distance_km": 0, "fare": 0}}
    ok, msg = complete_ride(rides, "R1", 5.5, 120.0)
    assert ok is True
    assert msg == "Ride completed"
    assert rides["R1"]["status"] == "completed"
    assert rides["R1"]["distance_km"] == 5.5
    assert rides["R1"]["fare"] == 120.0


def test_complete_ride_not_found():
    ok, msg = complete_ride({}, "R1", 5, 100)
    assert ok is False
    assert msg == "Ride not found"


@pytest.mark.parametrize("status", ["requested", "accepted", "completed", "cancelled"])
def test_complete_ride_wrong_status(status):
    rides = {"R1": {"status": status, "distance_km": 0, "fare": 0}}
    ok, msg = complete_ride(rides, "R1", 5, 100)
    assert ok is False
    assert msg == "Ride not in progress"


@pytest.mark.parametrize("dist,fare", [(0, 100), (-1, 100), (5, 0), (5, -20), (0, 0)])
def test_complete_ride_invalid_distance_or_fare(dist, fare):
    rides = {"R1": {"status": "in_progress", "distance_km": 0, "fare": 0}}
    ok, msg = complete_ride(rides, "R1", dist, fare)
    assert ok is False
    assert msg == "Invalid distance or fare"
    assert rides["R1"]["status"] == "in_progress"
