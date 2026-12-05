from student import get_students_by_year
import json
import pytest


def test_get_students_by_year_01_normal_example():
    result = get_students_by_year(students={'STU001': {'year': 2026}}, year=2026)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"STU001": {"year": 2026}}'

def test_get_students_by_year_02_empty_students():
    result = get_students_by_year(students={}, year=2026)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_students_by_year_03_none_input_students():
    with pytest.raises(AttributeError):
        get_students_by_year(students=None, year=2026)

def test_get_students_by_year_04_unmatched_key_students():
    with pytest.raises(TypeError):
        get_students_by_year(students={'__edge__': 1}, year=2026)

def test_get_students_by_year_05_zero_year():
    result = get_students_by_year(students={'STU001': {'year': 2026}}, year=0)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_students_by_year_06_one_year():
    result = get_students_by_year(students={'STU001': {'year': 2026}}, year=1)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_students_by_year_07_year():
    result = get_students_by_year(students={'STU001': {'year': 2026}}, year=10)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_students_by_year_08_year():
    result = get_students_by_year(students={'STU001': {'year': 2026}}, year=100)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_students_by_year_09_negative_year():
    result = get_students_by_year(students={'STU001': {'year': 2026}}, year=-1)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_students_by_year_10_lower_boundary_year():
    result = get_students_by_year(students={'STU001': {'year': 2026}}, year=2025)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'
