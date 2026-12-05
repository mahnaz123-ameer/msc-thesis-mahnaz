import pytest
from ride import get_cancellation_rate


def test_get_cancellation_rate_normal():
    rides = {
        "R1": {"driver_id": "D1", "status": "cancelled"},
        "R2": {"driver_id": "D1", "status": "completed"},
        "R3": {"driver_id": "D1", "status": "completed"},
        "R4": {"driver_id": "D2", "status": "cancelled"},
    }
    assert get_cancellation_rate(rides, "D1") == 33.33
    assert get_cancellation_rate(rides, "D2") == 100.0


def test_get_cancellation_rate_zero_and_no_rides():
    assert get_cancellation_rate({}, "D1") == 0.0
    rides = {"R1": {"driver_id": "D1", "status": "completed"}}
    assert get_cancellation_rate(rides, "D1") == 0.0


def test_get_cancellation_rate_invalid_raises():
    with pytest.raises(AttributeError):
        get_cancellation_rate(None, "D1")
