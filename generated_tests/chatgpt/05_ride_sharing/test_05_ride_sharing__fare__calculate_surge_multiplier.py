from fare import calculate_surge_multiplier
import json
import pytest


def test_calculate_surge_multiplier_01_normal_example():
    result = calculate_surge_multiplier(active_rides=10, available_drivers=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1.2'

def test_calculate_surge_multiplier_02_zero_active_rides():
    result = calculate_surge_multiplier(active_rides=0, available_drivers=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1.0'

def test_calculate_surge_multiplier_03_one_active_rides():
    result = calculate_surge_multiplier(active_rides=1, available_drivers=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1.0'

def test_calculate_surge_multiplier_04_active_rides():
    result = calculate_surge_multiplier(active_rides=100, available_drivers=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '2.5'

def test_calculate_surge_multiplier_05_negative_active_rides():
    result = calculate_surge_multiplier(active_rides=-1, available_drivers=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1.0'

def test_calculate_surge_multiplier_06_lower_boundary_active_rides():
    result = calculate_surge_multiplier(active_rides=9, available_drivers=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1.0'

def test_calculate_surge_multiplier_07_upper_boundary_active_rides():
    result = calculate_surge_multiplier(active_rides=11, available_drivers=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1.2'

def test_calculate_surge_multiplier_08_zero_available_drivers():
    result = calculate_surge_multiplier(active_rides=10, available_drivers=0)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '2.5'

def test_calculate_surge_multiplier_09_one_available_drivers():
    result = calculate_surge_multiplier(active_rides=10, available_drivers=1)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '2.5'

def test_calculate_surge_multiplier_10_available_drivers():
    result = calculate_surge_multiplier(active_rides=10, available_drivers=100)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1.0'
