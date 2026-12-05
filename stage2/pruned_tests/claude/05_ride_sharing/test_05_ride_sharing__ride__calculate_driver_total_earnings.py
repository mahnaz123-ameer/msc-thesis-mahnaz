import pytest
from ride import calculate_driver_total_earnings


def make_rides():
    return {
        "r1": {"driver_id": "d1", "status": "completed", "fare": 10.5},
        "r2": {"driver_id": "d1", "status": "completed", "fare": 20.25},
        "r3": {"driver_id": "d1", "status": "cancelled", "fare": 100.0},
        "r4": {"driver_id": "d2", "status": "completed", "fare": 50.0},
        "r5": {"driver_id": "d1", "status": "in_progress", "fare": 7.0},
    }


def test_sums_only_completed_rides_for_driver():
    assert calculate_driver_total_earnings(make_rides(), "d1") == 30.75


def test_other_driver_earnings():
    assert calculate_driver_total_earnings(make_rides(), "d2") == 50.0


def test_unknown_driver_returns_zero():
    assert calculate_driver_total_earnings(make_rides(), "d999") == 0


def test_empty_rides_returns_zero():
    assert calculate_driver_total_earnings({}, "d1") == 0


def test_no_completed_rides_returns_zero():
    rides = {"r1": {"driver_id": "d1", "status": "cancelled", "fare": 10.0}}
    assert calculate_driver_total_earnings(rides, "d1") == 0


def test_result_rounded_to_two_decimals():
    rides = {
        "r1": {"driver_id": "d1", "status": "completed", "fare": 0.1},
        "r2": {"driver_id": "d1", "status": "completed", "fare": 0.2},
    }
    assert calculate_driver_total_earnings(rides, "d1") == 0.3


def test_rounding_many_decimals():
    rides = {"r1": {"driver_id": "d1", "status": "completed", "fare": 12.3456}}
    assert calculate_driver_total_earnings(rides, "d1") == 12.35


def test_does_not_modify_input():
    rides = make_rides()
    before = {k: dict(v) for k, v in rides.items()}
    calculate_driver_total_earnings(rides, "d1")
    assert rides == before


def test_missing_fare_key_raises():
    rides = {"r1": {"driver_id": "d1", "status": "completed"}}
    with pytest.raises(KeyError):
        calculate_driver_total_earnings(rides, "d1")


def test_missing_driver_id_key_raises():
    rides = {"r1": {"status": "completed", "fare": 5.0}}
    with pytest.raises(KeyError):
        calculate_driver_total_earnings(rides, "d1")


def test_none_rides_raises():
    with pytest.raises(AttributeError):
        calculate_driver_total_earnings(None, "d1")


def test_list_rides_raises():
    with pytest.raises(AttributeError):
        calculate_driver_total_earnings([], "d1")


def test_non_numeric_fare_raises():
    rides = {"r1": {"driver_id": "d1", "status": "completed", "fare": "10"}}
    with pytest.raises(TypeError):
        calculate_driver_total_earnings(rides, "d1")
