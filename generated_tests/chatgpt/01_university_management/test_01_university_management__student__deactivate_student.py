from student import deactivate_student
import json
import pytest


def test_deactivate_student_01_normal_example():
    result = deactivate_student(students={'STU001': {'active': True}}, student_id='STU001')
    assert type(result).__name__ == 'tuple'

def test_deactivate_student_02_empty_students():
    result = deactivate_student(students={}, student_id='STU001')
    assert type(result).__name__ == 'tuple'

def test_deactivate_student_03_none_input_students():
    with pytest.raises(TypeError):
        deactivate_student(students=None, student_id='STU001')

def test_deactivate_student_04_unmatched_key_students():
    result = deactivate_student(students={'__edge__': 1}, student_id='STU001')
    assert type(result).__name__ == 'tuple'

def test_deactivate_student_05_empty_string_student_id():
    result = deactivate_student(students={'STU001': {'active': True}}, student_id='')
    assert type(result).__name__ == 'tuple'

def test_deactivate_student_06_missing_value_student_id():
    result = deactivate_student(students={'STU001': {'active': True}}, student_id='__missing__')
    assert type(result).__name__ == 'tuple'

def test_deactivate_student_07_none_input_student_id():
    result = deactivate_student(students={'STU001': {'active': True}}, student_id=None)
    assert type(result).__name__ == 'tuple'

def test_deactivate_student_08_alternate_value_student_id():
    result = deactivate_student(students={'STU001': {'active': True}}, student_id='STU001_edge')
    assert type(result).__name__ == 'tuple'

def test_deactivate_student_09_combined_boundary_inputs():
    result = deactivate_student(students={}, student_id='__missing__')
    assert type(result).__name__ == 'tuple'

def test_deactivate_student_10_combined_boundary_inputs():
    with pytest.raises(TypeError):
        deactivate_student(students=None, student_id='STU001_edge')
