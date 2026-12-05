import pytest
from ride import calculate_driver_total_earnings


def test_calculate_driver_total_earnings_normal():
    rides = {
        "R1": {"driver_id": "D1", "status": "completed", "fare": 100.254},
        "R2": {"driver_id": "D1", "status": "completed", "fare": 50.104},
        "R3": {"driver_id": "D1", "status": "cancelled", "fare": 999},
        "R4": {"driver_id": "D2", "status": "completed", "fare": 200},
    }
    assert calculate_driver_total_earnings(rides, "D1") == 150.36


def test_calculate_driver_total_earnings_empty_and_no_completed():
    assert calculate_driver_total_earnings({}, "D1") == 0
    rides = {"R1": {"driver_id": "D1", "status": "in_progress", "fare": 100}}
    assert calculate_driver_total_earnings(rides, "D1") == 0


def test_calculate_driver_total_earnings_invalid_raises():
    with pytest.raises(AttributeError):
        calculate_driver_total_earnings(None, "D1")
