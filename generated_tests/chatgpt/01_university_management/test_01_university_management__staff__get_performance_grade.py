from staff import get_performance_grade
import json
import pytest


def test_get_performance_grade_01_normal_example():
    result = get_performance_grade(score=2)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"Poor"'

def test_get_performance_grade_02_score():
    result = get_performance_grade(score=85)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"Outstanding"'

def test_get_performance_grade_03_zero_score():
    result = get_performance_grade(score=0)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"Poor"'

def test_get_performance_grade_04_one_score():
    result = get_performance_grade(score=1)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"Poor"'

def test_get_performance_grade_05_score():
    result = get_performance_grade(score=10)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"Outstanding"'

def test_get_performance_grade_06_score():
    result = get_performance_grade(score=100)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"Outstanding"'

def test_get_performance_grade_07_negative_score():
    result = get_performance_grade(score=-1)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"Poor"'

def test_get_performance_grade_08_upper_boundary_score():
    result = get_performance_grade(score=3)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"Average"'

def test_get_performance_grade_additional_09_boundary_value_score():
    result = get_performance_grade(score=7)
    assert type(result).__name__ == 'str'

def test_get_performance_grade_additional_10_boundary_value_score():
    result = get_performance_grade(score=1000)
    assert type(result).__name__ == 'str'
