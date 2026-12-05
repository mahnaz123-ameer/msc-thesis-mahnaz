import pytest
from ride import get_rider_rides


def make_rides():
    return {
        "r1": {"rider_id": "u1", "status": "completed"},
        "r2": {"rider_id": "u2", "status": "requested"},
        "r3": {"rider_id": "u1", "status": "cancelled"},
    }


def test_returns_rides_for_rider():
    assert set(get_rider_rides(make_rides(), "u1")) == {"r1", "r3"}


def test_single_ride():
    assert list(get_rider_rides(make_rides(), "u2")) == ["r2"]


def test_unknown_rider_empty():
    assert get_rider_rides(make_rides(), "u99") == {}


def test_empty_rides():
    assert get_rider_rides({}, "u1") == {}


def test_values_are_same_objects():
    rides = make_rides()
    assert get_rider_rides(rides, "u1")["r3"] is rides["r3"]


def test_input_unchanged():
    rides = make_rides()
    get_rider_rides(rides, "u1")
    assert len(rides) == 3


def test_id_type_sensitive():
    rides = {"r1": {"rider_id": 1}}
    assert get_rider_rides(rides, "1") == {}
    assert get_rider_rides(rides, 1) == rides


def test_missing_rider_key_raises():
    with pytest.raises(KeyError):
        get_rider_rides({"r1": {"driver_id": "d1"}}, "u1")


def test_none_rides_raises():
    with pytest.raises(AttributeError):
        get_rider_rides(None, "u1")
