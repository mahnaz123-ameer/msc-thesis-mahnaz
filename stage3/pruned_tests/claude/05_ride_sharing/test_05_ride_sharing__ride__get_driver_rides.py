import pytest
from ride import get_driver_rides


def make_rides():
    return {
        "r1": {"driver_id": "d1", "status": "completed"},
        "r2": {"driver_id": "d2", "status": "completed"},
        "r3": {"driver_id": "d1", "status": "cancelled"},
        "r4": {"driver_id": None, "status": "requested"},
    }


def test_returns_rides_for_driver():
    result = get_driver_rides(make_rides(), "d1")
    assert set(result) == {"r1", "r3"}


def test_includes_all_statuses():
    result = get_driver_rides(make_rides(), "d1")
    assert {r["status"] for r in result.values()} == {"completed", "cancelled"}


def test_single_ride_driver():
    assert list(get_driver_rides(make_rides(), "d2")) == ["r2"]


def test_unknown_driver_empty():
    assert get_driver_rides(make_rides(), "d9") == {}


def test_empty_rides():
    assert get_driver_rides({}, "d1") == {}


def test_none_driver_matches_unassigned():
    assert list(get_driver_rides(make_rides(), None)) == ["r4"]


def test_values_are_same_objects():
    rides = make_rides()
    result = get_driver_rides(rides, "d1")
    assert result["r1"] is rides["r1"]


def test_returns_new_dict():
    rides = {"r1": {"driver_id": "d1"}}
    result = get_driver_rides(rides, "d1")
    assert result == rides
    assert result is not rides


def test_missing_driver_key_raises():
    with pytest.raises(KeyError):
        get_driver_rides({"r1": {"status": "completed"}}, "d1")


def test_none_rides_raises():
    with pytest.raises(AttributeError):
        get_driver_rides(None, "d1")
