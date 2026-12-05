from courses import add_course
import json
import pytest


def test_add_course_01_normal_example():
    result = add_course(courses={}, course_id='COU001', name='Alice', credits=3)
    assert type(result).__name__ == 'tuple'

def test_add_course_02_none_input_courses():
    with pytest.raises(TypeError):
        add_course(courses=None, course_id='COU001', name='Alice', credits=3)

def test_add_course_03_unmatched_key_courses():
    result = add_course(courses={'__edge__': 1}, course_id='COU001', name='Alice', credits=3)
    assert type(result).__name__ == 'tuple'

def test_add_course_04_empty_string_course_id():
    result = add_course(courses={}, course_id='', name='Alice', credits=3)
    assert type(result).__name__ == 'tuple'

def test_add_course_05_missing_value_course_id():
    result = add_course(courses={}, course_id='__missing__', name='Alice', credits=3)
    assert type(result).__name__ == 'tuple'

def test_add_course_06_none_input_course_id():
    result = add_course(courses={}, course_id=None, name='Alice', credits=3)
    assert type(result).__name__ == 'tuple'

def test_add_course_07_alternate_value_course_id():
    result = add_course(courses={}, course_id='COU001_edge', name='Alice', credits=3)
    assert type(result).__name__ == 'tuple'

def test_add_course_08_empty_string_name():
    result = add_course(courses={}, course_id='COU001', name='', credits=3)
    assert type(result).__name__ == 'tuple'

def test_add_course_09_missing_value_name():
    result = add_course(courses={}, course_id='COU001', name='__missing__', credits=3)
    assert type(result).__name__ == 'tuple'

def test_add_course_10_none_input_name():
    result = add_course(courses={}, course_id='COU001', name=None, credits=3)
    assert type(result).__name__ == 'tuple'
