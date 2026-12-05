from driver import calculate_level
import json
import pytest


def test_calculate_level_01_normal_example():
    result = calculate_level(total_rides=500)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"Platinum"'

def test_calculate_level_02_total_rides():
    result = calculate_level(total_rides=10)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"Bronze"'

def test_calculate_level_03_zero_total_rides():
    result = calculate_level(total_rides=0)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"Bronze"'

def test_calculate_level_04_one_total_rides():
    result = calculate_level(total_rides=1)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"Bronze"'

def test_calculate_level_05_total_rides():
    result = calculate_level(total_rides=100)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"Silver"'

def test_calculate_level_06_negative_total_rides():
    result = calculate_level(total_rides=-1)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"Bronze"'

def test_calculate_level_07_lower_boundary_total_rides():
    result = calculate_level(total_rides=499)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"Gold"'

def test_calculate_level_08_upper_boundary_total_rides():
    result = calculate_level(total_rides=501)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"Platinum"'

def test_calculate_level_additional_09_boundary_value_total_rides():
    result = calculate_level(total_rides=2)
    assert type(result).__name__ == 'str'

def test_calculate_level_additional_10_boundary_value_total_rides():
    result = calculate_level(total_rides=3)
    assert type(result).__name__ == 'str'
