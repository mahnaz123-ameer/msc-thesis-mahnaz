import pytest
from ride import count_completed_rides


def make_rides():
    return {
        "r1": {"driver_id": "d1", "status": "completed"},
        "r2": {"driver_id": "d1", "status": "completed"},
        "r3": {"driver_id": "d1", "status": "cancelled"},
        "r4": {"driver_id": "d2", "status": "completed"},
        "r5": {"driver_id": "d1", "status": "in_progress"},
    }


def test_counts_completed_for_driver():
    assert count_completed_rides(make_rides(), "d1") == 2


def test_counts_other_driver():
    assert count_completed_rides(make_rides(), "d2") == 1


def test_unknown_driver_zero():
    assert count_completed_rides(make_rides(), "d3") == 0


def test_empty_rides_zero():
    assert count_completed_rides({}, "d1") == 0


def test_returns_int():
    assert isinstance(count_completed_rides(make_rides(), "d1"), int)


def test_no_completed_rides():
    rides = {"r1": {"driver_id": "d1", "status": "requested"}}
    assert count_completed_rides(rides, "d1") == 0


def test_status_case_sensitive():
    rides = {"r1": {"driver_id": "d1", "status": "Completed"}}
    assert count_completed_rides(rides, "d1") == 0


def test_driver_id_type_sensitive():
    rides = {"r1": {"driver_id": 1, "status": "completed"}}
    assert count_completed_rides(rides, "1") == 0
    assert count_completed_rides(rides, 1) == 1


def test_many_rides():
    rides = {f"r{i}": {"driver_id": "d1", "status": "completed"} for i in range(100)}
    assert count_completed_rides(rides, "d1") == 100


def test_missing_driver_key_raises():
    with pytest.raises(KeyError):
        count_completed_rides({"r1": {"status": "completed"}}, "d1")


def test_none_rides_raises():
    with pytest.raises(AttributeError):
        count_completed_rides(None, "d1")
