from fare import estimate_fare_range
import json
import pytest


def test_estimate_fare_range_01_normal_example():
    result = estimate_fare_range(ride_type='standard', distance_km=12.5)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"min": 227.5, "max": 756.25}'



def test_estimate_fare_range_04_none_input_ride_type():
    result = estimate_fare_range(ride_type=None, distance_km=12.5)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"min": 227.5, "max": 756.25}'



def test_estimate_fare_range_07_one_distance_km():
    result = estimate_fare_range(ride_type='standard', distance_km=1)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"min": 55.0, "max": 152.5}'



def test_estimate_fare_range_10_negative_distance_km():
    result = estimate_fare_range(ride_type='standard', distance_km=-1)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'
