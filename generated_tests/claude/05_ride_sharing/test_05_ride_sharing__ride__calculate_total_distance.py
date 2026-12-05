import pytest
from ride import calculate_total_distance


def make_rides():
    return {
        "r1": {"driver_id": "d1", "status": "completed", "distance_km": 5.5},
        "r2": {"driver_id": "d1", "status": "completed", "distance_km": 12.25},
        "r3": {"driver_id": "d1", "status": "cancelled", "distance_km": 100.0},
        "r4": {"driver_id": "d2", "status": "completed", "distance_km": 8.0},
        "r5": {"driver_id": "d1", "status": "requested", "distance_km": 3.0},
    }


def test_sums_completed_distance_for_driver():
    assert calculate_total_distance(make_rides(), "d1") == 17.75


def test_other_driver_distance():
    assert calculate_total_distance(make_rides(), "d2") == 8.0


def test_unknown_driver_returns_zero():
    assert calculate_total_distance(make_rides(), "nobody") == 0


def test_empty_rides_returns_zero():
    assert calculate_total_distance({}, "d1") == 0


def test_only_non_completed_rides_returns_zero():
    rides = {
        "r1": {"driver_id": "d1", "status": "in_progress", "distance_km": 4.0},
        "r2": {"driver_id": "d1", "status": "accepted", "distance_km": 2.0},
    }
    assert calculate_total_distance(rides, "d1") == 0


def test_rounds_to_two_decimals():
    rides = {"r1": {"driver_id": "d1", "status": "completed", "distance_km": 1.23456}}
    assert calculate_total_distance(rides, "d1") == 1.23


def test_float_accumulation_rounded():
    rides = {
        "a": {"driver_id": "d1", "status": "completed", "distance_km": 0.1},
        "b": {"driver_id": "d1", "status": "completed", "distance_km": 0.2},
    }
    assert calculate_total_distance(rides, "d1") == 0.3


def test_integer_distances():
    rides = {
        "a": {"driver_id": 1, "status": "completed", "distance_km": 3},
        "b": {"driver_id": 1, "status": "completed", "distance_km": 4},
    }
    assert calculate_total_distance(rides, 1) == 7


def test_missing_distance_key_raises():
    rides = {"r1": {"driver_id": "d1", "status": "completed"}}
    with pytest.raises(KeyError):
        calculate_total_distance(rides, "d1")


def test_missing_status_key_raises():
    rides = {"r1": {"driver_id": "d1", "distance_km": 3.0}}
    with pytest.raises(KeyError):
        calculate_total_distance(rides, "d1")


def test_none_rides_raises():
    with pytest.raises(AttributeError):
        calculate_total_distance(None, "d1")


def test_string_distance_raises():
    rides = {"r1": {"driver_id": "d1", "status": "completed", "distance_km": "5"}}
    with pytest.raises(TypeError):
        calculate_total_distance(rides, "d1")
