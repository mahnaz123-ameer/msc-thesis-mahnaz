import pytest
from ride import get_rider_rides


def test_get_rider_rides_normal():
    rides = {
        "R1": {"rider_id": "U1", "status": "requested"},
        "R2": {"rider_id": "U1", "status": "completed"},
        "R3": {"rider_id": "U2", "status": "completed"},
    }
    res = get_rider_rides(rides, "U1")
    assert set(res.keys()) == {"R1", "R2"}


def test_get_rider_rides_empty_and_no_match():
    assert get_rider_rides({}, "U1") == {}
    assert get_rider_rides({"R1": {"rider_id": "U2"}}, "U1") == {}


def test_get_rider_rides_invalid_raises():
    with pytest.raises(AttributeError):
        get_rider_rides(None, "U1")
