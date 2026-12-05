from courses import get_student_courses
import json
import pytest


def test_get_student_courses_01_normal_example():
    result = get_student_courses(courses={'COU001': {'enrolled': []}}, student_id='STU001')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_student_courses_02_empty_courses():
    result = get_student_courses(courses={}, student_id='STU001')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_student_courses_03_none_input_courses():
    with pytest.raises(AttributeError):
        get_student_courses(courses=None, student_id='STU001')

def test_get_student_courses_04_unmatched_key_courses():
    with pytest.raises(TypeError):
        get_student_courses(courses={'__edge__': 1}, student_id='STU001')

def test_get_student_courses_05_empty_string_student_id():
    result = get_student_courses(courses={'COU001': {'enrolled': []}}, student_id='')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_student_courses_06_missing_value_student_id():
    result = get_student_courses(courses={'COU001': {'enrolled': []}}, student_id='__missing__')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_student_courses_07_none_input_student_id():
    result = get_student_courses(courses={'COU001': {'enrolled': []}}, student_id=None)
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_student_courses_08_alternate_value_student_id():
    result = get_student_courses(courses={'COU001': {'enrolled': []}}, student_id='STU001_edge')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_student_courses_09_combined_boundary_inputs():
    result = get_student_courses(courses={}, student_id='__missing__')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_student_courses_10_combined_boundary_inputs():
    with pytest.raises(AttributeError):
        get_student_courses(courses=None, student_id='STU001_edge')
