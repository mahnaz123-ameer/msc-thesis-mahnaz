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



def test_get_student_courses_07_none_input_student_id():
    result = get_student_courses(courses={'COU001': {'enrolled': []}}, student_id=None)
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'



