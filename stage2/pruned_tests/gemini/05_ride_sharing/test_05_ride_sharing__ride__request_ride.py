import pytest
from ride import request_ride


@pytest.mark.parametrize("ride_type", ["bike", "car", "cng", "auto", "premium"])
def test_request_ride_valid_types(ride_type):
    rides = {}
    ok, msg = request_ride(rides, "R1", "U1", "A", "B", ride_type=ride_type)
    assert ok is True
    assert msg == "Ride requested"
    assert rides["R1"] == {
        "rider_id": "U1",
        "driver_id": None,
        "pickup": "A",
        "dropoff": "B",
        "type": ride_type,
        "status": "requested",
        "fare": 0,
        "distance_km": 0,
    }


def test_request_ride_default_type():
    rides = {}
    ok, _ = request_ride(rides, "R1", "U1", "A", "B")
    assert ok is True
    assert rides["R1"]["type"] == "bike"


def test_request_ride_duplicate_id():
    rides = {}
    request_ride(rides, "R1", "U1", "A", "B")
    ok, msg = request_ride(rides, "R1", "U2", "C", "D")
    assert ok is False
    assert msg == "Ride ID already exists"


@pytest.mark.parametrize("bad_type", ["bus", "", None])
def test_request_ride_invalid_type(bad_type):
    rides = {}
    ok, msg = request_ride(rides, "R1", "U1", "A", "B", ride_type=bad_type)
    assert ok is False
    assert msg == "Invalid ride type"
    assert rides == {}
