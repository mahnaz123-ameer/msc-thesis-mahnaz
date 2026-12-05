from courses import register_student_for_course
import json
import pytest


def test_register_student_for_course_01_normal_example():
    result = register_student_for_course(courses={'COU001': {'enrolled': [], 'active': True, 'max_students': 10}}, student_id='STU001', course_id='COU001')
    assert type(result).__name__ == 'tuple'

def test_register_student_for_course_02_empty_courses():
    result = register_student_for_course(courses={}, student_id='STU001', course_id='COU001')
    assert type(result).__name__ == 'tuple'

def test_register_student_for_course_03_none_input_courses():
    with pytest.raises(TypeError):
        register_student_for_course(courses=None, student_id='STU001', course_id='COU001')

def test_register_student_for_course_04_unmatched_key_courses():
    result = register_student_for_course(courses={'__edge__': 1}, student_id='STU001', course_id='COU001')
    assert type(result).__name__ == 'tuple'

def test_register_student_for_course_05_empty_string_student_id():
    result = register_student_for_course(courses={'COU001': {'enrolled': [], 'active': True, 'max_students': 10}}, student_id='', course_id='COU001')
    assert type(result).__name__ == 'tuple'

def test_register_student_for_course_06_missing_value_student_id():
    result = register_student_for_course(courses={'COU001': {'enrolled': [], 'active': True, 'max_students': 10}}, student_id='__missing__', course_id='COU001')
    assert type(result).__name__ == 'tuple'

def test_register_student_for_course_07_none_input_student_id():
    result = register_student_for_course(courses={'COU001': {'enrolled': [], 'active': True, 'max_students': 10}}, student_id=None, course_id='COU001')
    assert type(result).__name__ == 'tuple'

def test_register_student_for_course_08_alternate_value_student_id():
    result = register_student_for_course(courses={'COU001': {'enrolled': [], 'active': True, 'max_students': 10}}, student_id='STU001_edge', course_id='COU001')
    assert type(result).__name__ == 'tuple'

def test_register_student_for_course_09_empty_string_course_id():
    result = register_student_for_course(courses={'COU001': {'enrolled': [], 'active': True, 'max_students': 10}}, student_id='STU001', course_id='')
    assert type(result).__name__ == 'tuple'

def test_register_student_for_course_10_missing_value_course_id():
    result = register_student_for_course(courses={'COU001': {'enrolled': [], 'active': True, 'max_students': 10}}, student_id='STU001', course_id='__missing__')
    assert type(result).__name__ == 'tuple'
