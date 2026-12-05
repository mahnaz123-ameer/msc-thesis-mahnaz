import pytest
from ride import get_active_rides


def make_rides():
    return {
        "r1": {"status": "requested"},
        "r2": {"status": "accepted"},
        "r3": {"status": "in_progress"},
        "r4": {"status": "completed"},
        "r5": {"status": "cancelled"},
    }


def test_returns_only_active_rides():
    result = get_active_rides(make_rides())
    assert set(result.keys()) == {"r1", "r2", "r3"}


def test_preserves_ride_data():
    rides = make_rides()
    result = get_active_rides(rides)
    assert result["r1"] is rides["r1"]


def test_empty_rides():
    assert get_active_rides({}) == {}


def test_no_active_rides():
    rides = {"a": {"status": "completed"}, "b": {"status": "cancelled"}}
    assert get_active_rides(rides) == {}


def test_all_active():
    rides = {"a": {"status": "requested"}, "b": {"status": "in_progress"}}
    assert get_active_rides(rides) == rides


def test_returns_new_dict():
    rides = {"a": {"status": "requested"}}
    result = get_active_rides(rides)
    assert result is not rides


def test_unknown_status_excluded():
    rides = {"a": {"status": "pending"}, "b": {"status": "REQUESTED"}}
    assert get_active_rides(rides) == {}


def test_input_not_modified():
    rides = make_rides()
    get_active_rides(rides)
    assert len(rides) == 5


def test_missing_status_raises():
    with pytest.raises(KeyError):
        get_active_rides({"a": {}})


def test_none_raises():
    with pytest.raises(AttributeError):
        get_active_rides(None)
