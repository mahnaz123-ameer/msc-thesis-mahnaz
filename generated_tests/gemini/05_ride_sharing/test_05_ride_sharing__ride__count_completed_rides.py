import pytest
from ride import count_completed_rides


def test_count_completed_rides_normal():
    rides = {
        "R1": {"driver_id": "D1", "status": "completed"},
        "R2": {"driver_id": "D1", "status": "completed"},
        "R3": {"driver_id": "D1", "status": "cancelled"},
        "R4": {"driver_id": "D2", "status": "completed"},
    }
    assert count_completed_rides(rides, "D1") == 2
    assert count_completed_rides(rides, "D2") == 1
    assert count_completed_rides(rides, "D3") == 0


def test_count_completed_rides_empty():
    assert count_completed_rides({}, "D1") == 0


def test_count_completed_rides_invalid_raises():
    with pytest.raises(AttributeError):
        count_completed_rides(None, "D1")
