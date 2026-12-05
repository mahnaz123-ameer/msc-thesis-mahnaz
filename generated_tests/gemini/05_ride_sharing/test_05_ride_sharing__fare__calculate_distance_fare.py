import pytest
from fare import calculate_distance_fare

def test_calculate_distance_fare_normal_cases():
    # Testing known ride types with positive distances
    assert calculate_distance_fare(5, "bike") == 60.0
    assert calculate_distance_fare(10, "cng") == 150.0
    assert calculate_distance_fare(4.5, "auto") == 63.0
    assert calculate_distance_fare(2.25, "car") == 56.25
    assert calculate_distance_fare(8, "premium") == 320.0

def test_calculate_distance_fare_unknown_ride_type():
    # Unknown ride types should default to rate 15
    assert calculate_distance_fare(10, "unknown_type") == 150.0
    assert calculate_distance_fare(5, "") == 75.0

def test_calculate_distance_fare_edge_cases():
    # Distance of zero should return None
    assert calculate_distance_fare(0, "car") is None
    
    # Very small positive distance
    assert calculate_distance_fare(0.01, "bike") == 0.12

def test_calculate_distance_fare_invalid_inputs():
    # Negative distances should return None
    assert calculate_distance_fare(-5, "car") == None
    assert calculate_distance_fare(-0.01, "bike") == None

def test_calculate_distance_fare_rounding():
    # Ensure proper rounding to 2 decimal places
    # 3.333 * 25 = 83.325 -> rounds to 83.32 (using standard Python round)
    assert calculate_distance_fare(3.333, "car") == round(3.333 * 25, 2)
