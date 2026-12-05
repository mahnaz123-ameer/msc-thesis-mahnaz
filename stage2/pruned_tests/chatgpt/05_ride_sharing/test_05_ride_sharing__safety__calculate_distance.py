from safety import calculate_distance
import json
import pytest


def test_calculate_distance_01_normal_example():
    result = calculate_distance(point1=[10, 11], point2=[10, 11])
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_distance_02_empty_point1():
    result = calculate_distance(point1=[], point2=[10, 11])
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_distance_03_none_input_point1():
    result = calculate_distance(point1=None, point2=[10, 11])
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_distance_04_single_element_point1():
    with pytest.raises(ValueError):
        calculate_distance(point1=[1], point2=[10, 11])

def test_calculate_distance_05_duplicate_elements_point1():
    result = calculate_distance(point1=[1, 1], point2=[10, 11])
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '13.4536'

def test_calculate_distance_06_empty_point2():
    result = calculate_distance(point1=[10, 11], point2=[])
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_distance_07_none_input_point2():
    result = calculate_distance(point1=[10, 11], point2=None)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_distance_08_single_element_point2():
    with pytest.raises(ValueError):
        calculate_distance(point1=[10, 11], point2=[1])

def test_calculate_distance_09_duplicate_elements_point2():
    result = calculate_distance(point1=[10, 11], point2=[1, 1])
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '13.4536'

def test_calculate_distance_10_combined_boundary_inputs():
    result = calculate_distance(point1=[], point2=None)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'
