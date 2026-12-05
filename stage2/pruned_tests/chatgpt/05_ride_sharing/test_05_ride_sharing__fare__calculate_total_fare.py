from fare import calculate_total_fare
import json
import pytest


def test_calculate_total_fare_01_normal_example():
    result = calculate_total_fare(ride_type='standard', distance_km=12.5, duration_mins=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '247.5'

def test_calculate_total_fare_02_empty_string_ride_type():
    result = calculate_total_fare(ride_type='', distance_km=12.5, duration_mins=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '247.5'

def test_calculate_total_fare_03_missing_value_ride_type():
    result = calculate_total_fare(ride_type='__missing__', distance_km=12.5, duration_mins=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '247.5'

def test_calculate_total_fare_04_none_input_ride_type():
    result = calculate_total_fare(ride_type=None, distance_km=12.5, duration_mins=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '247.5'

def test_calculate_total_fare_05_alternate_value_ride_type():
    result = calculate_total_fare(ride_type='standard_edge', distance_km=12.5, duration_mins=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '247.5'

def test_calculate_total_fare_06_zero_distance_km():
    result = calculate_total_fare(ride_type='standard', distance_km=0, duration_mins=10)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_total_fare_07_one_distance_km():
    result = calculate_total_fare(ride_type='standard', distance_km=1, duration_mins=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '75.0'

def test_calculate_total_fare_08_distance_km():
    result = calculate_total_fare(ride_type='standard', distance_km=10, duration_mins=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '210.0'

def test_calculate_total_fare_09_distance_km():
    result = calculate_total_fare(ride_type='standard', distance_km=100, duration_mins=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1560.0'

def test_calculate_total_fare_10_negative_distance_km():
    result = calculate_total_fare(ride_type='standard', distance_km=-1, duration_mins=10)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'
