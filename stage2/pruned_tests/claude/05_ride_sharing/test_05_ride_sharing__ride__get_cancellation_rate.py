import pytest
from ride import get_cancellation_rate


def test_half_cancelled():
    rides = {
        "r1": {"driver_id": "d1", "status": "cancelled"},
        "r2": {"driver_id": "d1", "status": "completed"},
    }
    assert get_cancellation_rate(rides, "d1") == 50.0


def test_all_cancelled():
    rides = {
        "r1": {"driver_id": "d1", "status": "cancelled"},
        "r2": {"driver_id": "d1", "status": "cancelled"},
    }
    assert get_cancellation_rate(rides, "d1") == 100.0


def test_none_cancelled():
    rides = {"r1": {"driver_id": "d1", "status": "completed"}}
    assert get_cancellation_rate(rides, "d1") == 0.0


def test_no_rides_for_driver_returns_zero():
    rides = {"r1": {"driver_id": "d2", "status": "cancelled"}}
    result = get_cancellation_rate(rides, "d1")
    assert result == 0.0
    assert isinstance(result, float)


def test_empty_rides_returns_zero():
    assert get_cancellation_rate({}, "d1") == 0.0


def test_rounding_one_third():
    rides = {
        "r1": {"driver_id": "d1", "status": "cancelled"},
        "r2": {"driver_id": "d1", "status": "completed"},
        "r3": {"driver_id": "d1", "status": "requested"},
    }
    assert get_cancellation_rate(rides, "d1") == 33.33


def test_rounding_two_thirds():
    rides = {
        "r1": {"driver_id": "d1", "status": "cancelled"},
        "r2": {"driver_id": "d1", "status": "cancelled"},
        "r3": {"driver_id": "d1", "status": "completed"},
    }
    assert get_cancellation_rate(rides, "d1") == 66.67


def test_other_drivers_ignored():
    rides = {
        "r1": {"driver_id": "d1", "status": "completed"},
        "r2": {"driver_id": "d2", "status": "cancelled"},
        "r3": {"driver_id": "d2", "status": "cancelled"},
    }
    assert get_cancellation_rate(rides, "d1") == 0.0
    assert get_cancellation_rate(rides, "d2") == 100.0


def test_all_statuses_count_in_denominator():
    rides = {
        "r1": {"driver_id": "d1", "status": "cancelled"},
        "r2": {"driver_id": "d1", "status": "requested"},
        "r3": {"driver_id": "d1", "status": "accepted"},
        "r4": {"driver_id": "d1", "status": "in_progress"},
    }
    assert get_cancellation_rate(rides, "d1") == 25.0


def test_missing_driver_id_raises():
    with pytest.raises(KeyError):
        get_cancellation_rate({"r1": {"status": "cancelled"}}, "d1")


def test_missing_status_raises():
    with pytest.raises(KeyError):
        get_cancellation_rate({"r1": {"driver_id": "d1"}}, "d1")


def test_none_rides_raises():
    with pytest.raises(AttributeError):
        get_cancellation_rate(None, "d1")
