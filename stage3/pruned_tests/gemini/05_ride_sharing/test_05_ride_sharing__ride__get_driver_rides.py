import pytest
from ride import get_driver_rides


def test_get_driver_rides_normal():
    rides = {
        "R1": {"driver_id": "D1", "status": "completed"},
        "R2": {"driver_id": "D1", "status": "cancelled"},
        "R3": {"driver_id": "D2", "status": "completed"},
    }
    res = get_driver_rides(rides, "D1")
    assert set(res.keys()) == {"R1", "R2"}


def test_get_driver_rides_empty_and_no_match():
    assert get_driver_rides({}, "D1") == {}
    assert get_driver_rides({"R1": {"driver_id": "D2"}}, "D1") == {}


def test_get_driver_rides_invalid_raises():
    with pytest.raises(AttributeError):
        get_driver_rides(None, "D1")
