from safety import is_ride_duration_suspicious
import json
import pytest


def test_is_ride_duration_suspicious_01_normal_example():
    result = is_ride_duration_suspicious(duration_mins=10, distance_km=12.5)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_is_ride_duration_suspicious_02_zero_duration_mins():
    result = is_ride_duration_suspicious(duration_mins=0, distance_km=12.5)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_is_ride_duration_suspicious_03_one_duration_mins():
    result = is_ride_duration_suspicious(duration_mins=1, distance_km=12.5)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_is_ride_duration_suspicious_04_duration_mins():
    result = is_ride_duration_suspicious(duration_mins=100, distance_km=12.5)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_is_ride_duration_suspicious_05_negative_duration_mins():
    result = is_ride_duration_suspicious(duration_mins=-1, distance_km=12.5)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_is_ride_duration_suspicious_06_lower_boundary_duration_mins():
    result = is_ride_duration_suspicious(duration_mins=9, distance_km=12.5)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_is_ride_duration_suspicious_07_upper_boundary_duration_mins():
    result = is_ride_duration_suspicious(duration_mins=11, distance_km=12.5)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_is_ride_duration_suspicious_08_zero_distance_km():
    result = is_ride_duration_suspicious(duration_mins=10, distance_km=0)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_is_ride_duration_suspicious_09_one_distance_km():
    result = is_ride_duration_suspicious(duration_mins=10, distance_km=1)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_is_ride_duration_suspicious_10_distance_km():
    result = is_ride_duration_suspicious(duration_mins=10, distance_km=10)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'
