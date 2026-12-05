import pytest
from ride import get_active_rides


def test_get_active_rides_normal():
    rides = {
        "R1": {"status": "requested"},
        "R2": {"status": "accepted"},
        "R3": {"status": "in_progress"},
        "R4": {"status": "completed"},
        "R5": {"status": "cancelled"},
    }
    res = get_active_rides(rides)
    assert set(res.keys()) == {"R1", "R2", "R3"}


def test_get_active_rides_empty_and_none_active():
    assert get_active_rides({}) == {}
    assert get_active_rides({"R1": {"status": "completed"}}) == {}


def test_get_active_rides_invalid_raises():
    with pytest.raises(AttributeError):
        get_active_rides(None)
