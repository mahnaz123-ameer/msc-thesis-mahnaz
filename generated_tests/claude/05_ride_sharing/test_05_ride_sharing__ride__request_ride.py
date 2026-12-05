import pytest
from ride import request_ride


def test_request_ride_default_type():
    rides = {}
    assert request_ride(rides, "r1", "u1", "A", "B") == (True, "Ride requested")
    assert rides["r1"] == {
        "rider_id": "u1", "driver_id": None,
        "pickup": "A", "dropoff": "B",
        "type": "bike", "status": "requested",
        "fare": 0, "distance_km": 0,
    }


@pytest.mark.parametrize("ride_type", ["bike", "car", "cng", "auto", "premium"])
def test_all_valid_types(ride_type):
    rides = {}
    ok, msg = request_ride(rides, "r1", "u1", "A", "B", ride_type)
    assert ok is True
    assert msg == "Ride requested"
    assert rides["r1"]["type"] == ride_type


def test_duplicate_ride_id():
    rides = {}
    request_ride(rides, "r1", "u1", "A", "B")
    assert request_ride(rides, "r1", "u2", "C", "D") == (False, "Ride ID already exists")
    assert rides["r1"]["rider_id"] == "u1"


def test_duplicate_checked_before_type():
    rides = {"r1": {}}
    assert request_ride(rides, "r1", "u1", "A", "B", "plane") == (False, "Ride ID already exists")


@pytest.mark.parametrize("ride_type", ["plane", "", "Car", "BIKE", None])
def test_invalid_type(ride_type):
    rides = {}
    assert request_ride(rides, "r1", "u1", "A", "B", ride_type) == (False, "Invalid ride type")
    assert rides == {}


def test_multiple_rides_added():
    rides = {}
    request_ride(rides, "r1", "u1", "A", "B")
    request_ride(rides, "r2", "u1", "B", "C", "car")
    assert set(rides) == {"r1", "r2"}


def test_pickup_dropoff_stored_as_given():
    rides = {}
    pickup = (23.8, 90.4)
    dropoff = (23.7, 90.3)
    request_ride(rides, "r1", "u1", pickup, dropoff, "car")
    assert rides["r1"]["pickup"] == pickup
    assert rides["r1"]["dropoff"] == dropoff


def test_none_rides_raises():
    with pytest.raises(TypeError):
        request_ride(None, "r1", "u1", "A", "B")
