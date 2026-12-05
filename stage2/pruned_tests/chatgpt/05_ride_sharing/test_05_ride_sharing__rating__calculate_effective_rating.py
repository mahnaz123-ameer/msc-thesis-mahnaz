from rating import calculate_effective_rating
import json
import pytest


def test_calculate_effective_rating_01_normal_example():
    result = calculate_effective_rating(raw_rating=4.5, penalty_points=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '3.5'

def test_calculate_effective_rating_02_zero_raw_rating():
    result = calculate_effective_rating(raw_rating=0, penalty_points=10)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_effective_rating_03_one_raw_rating():
    result = calculate_effective_rating(raw_rating=1, penalty_points=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1.0'

def test_calculate_effective_rating_04_raw_rating():
    result = calculate_effective_rating(raw_rating=10, penalty_points=10)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_effective_rating_05_raw_rating():
    result = calculate_effective_rating(raw_rating=100, penalty_points=10)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_effective_rating_06_negative_raw_rating():
    result = calculate_effective_rating(raw_rating=-1, penalty_points=10)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_effective_rating_07_lower_boundary_raw_rating():
    result = calculate_effective_rating(raw_rating=3.5, penalty_points=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '2.5'

def test_calculate_effective_rating_08_upper_boundary_raw_rating():
    result = calculate_effective_rating(raw_rating=5.5, penalty_points=10)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_effective_rating_09_zero_penalty_points():
    result = calculate_effective_rating(raw_rating=4.5, penalty_points=0)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '4.5'

def test_calculate_effective_rating_10_one_penalty_points():
    result = calculate_effective_rating(raw_rating=4.5, penalty_points=1)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '4.4'
