import pytest
from ride import calculate_total_distance


def test_calculate_total_distance_normal():
    rides = {
        "R1": {"driver_id": "D1", "status": "completed", "distance_km": 3.333},
        "R2": {"driver_id": "D1", "status": "completed", "distance_km": 6.666},
        "R3": {"driver_id": "D1", "status": "requested", "distance_km": 10},
        "R4": {"driver_id": "D2", "status": "completed", "distance_km": 50},
    }
    assert calculate_total_distance(rides, "D1") == 10.0


def test_calculate_total_distance_empty():
    assert calculate_total_distance({}, "D1") == 0


def test_calculate_total_distance_invalid_raises():
    with pytest.raises(AttributeError):
        calculate_total_distance(None, "D1")
