from courses import drop_course
import json
import pytest


def test_drop_course_01_normal_example():
    result = drop_course(courses={'COU001': {'enrolled': []}}, student_id='STU001', course_id='COU001')
    assert type(result).__name__ == 'tuple'

def test_drop_course_02_empty_courses():
    result = drop_course(courses={}, student_id='STU001', course_id='COU001')
    assert type(result).__name__ == 'tuple'

def test_drop_course_03_none_input_courses():
    with pytest.raises(TypeError):
        drop_course(courses=None, student_id='STU001', course_id='COU001')

def test_drop_course_04_unmatched_key_courses():
    result = drop_course(courses={'__edge__': 1}, student_id='STU001', course_id='COU001')
    assert type(result).__name__ == 'tuple'



def test_drop_course_07_none_input_student_id():
    result = drop_course(courses={'COU001': {'enrolled': []}}, student_id=None, course_id='COU001')
    assert type(result).__name__ == 'tuple'


def test_drop_course_09_empty_string_course_id():
    result = drop_course(courses={'COU001': {'enrolled': []}}, student_id='STU001', course_id='')
    assert type(result).__name__ == 'tuple'

