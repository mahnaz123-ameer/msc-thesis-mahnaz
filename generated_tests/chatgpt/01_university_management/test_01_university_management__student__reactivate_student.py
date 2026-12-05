from student import reactivate_student
import json
import pytest


def test_reactivate_student_01_normal_example():
    result = reactivate_student(students={'STU001': {'active': False}}, student_id='STU001')
    assert type(result).__name__ == 'tuple'

def test_reactivate_student_02_empty_students():
    result = reactivate_student(students={}, student_id='STU001')
    assert type(result).__name__ == 'tuple'

def test_reactivate_student_03_none_input_students():
    with pytest.raises(TypeError):
        reactivate_student(students=None, student_id='STU001')

def test_reactivate_student_04_unmatched_key_students():
    result = reactivate_student(students={'__edge__': 1}, student_id='STU001')
    assert type(result).__name__ == 'tuple'

def test_reactivate_student_05_empty_string_student_id():
    result = reactivate_student(students={'STU001': {'active': False}}, student_id='')
    assert type(result).__name__ == 'tuple'

def test_reactivate_student_06_missing_value_student_id():
    result = reactivate_student(students={'STU001': {'active': False}}, student_id='__missing__')
    assert type(result).__name__ == 'tuple'

def test_reactivate_student_07_none_input_student_id():
    result = reactivate_student(students={'STU001': {'active': False}}, student_id=None)
    assert type(result).__name__ == 'tuple'

def test_reactivate_student_08_alternate_value_student_id():
    result = reactivate_student(students={'STU001': {'active': False}}, student_id='STU001_edge')
    assert type(result).__name__ == 'tuple'

def test_reactivate_student_09_combined_boundary_inputs():
    result = reactivate_student(students={}, student_id='__missing__')
    assert type(result).__name__ == 'tuple'

def test_reactivate_student_10_combined_boundary_inputs():
    with pytest.raises(TypeError):
        reactivate_student(students=None, student_id='STU001_edge')
