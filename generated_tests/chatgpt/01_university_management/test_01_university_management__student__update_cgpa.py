from student import update_cgpa
import json
import pytest


def test_update_cgpa_01_normal_example():
    result = update_cgpa(students={'STU001': {'cgpa': 3.5}}, student_id='STU001', cgpa=3.5)
    assert type(result).__name__ == 'tuple'

def test_update_cgpa_02_empty_students():
    result = update_cgpa(students={}, student_id='STU001', cgpa=3.5)
    assert type(result).__name__ == 'tuple'

def test_update_cgpa_03_none_input_students():
    with pytest.raises(TypeError):
        update_cgpa(students=None, student_id='STU001', cgpa=3.5)

def test_update_cgpa_04_unmatched_key_students():
    result = update_cgpa(students={'__edge__': 1}, student_id='STU001', cgpa=3.5)
    assert type(result).__name__ == 'tuple'

def test_update_cgpa_05_empty_string_student_id():
    result = update_cgpa(students={'STU001': {'cgpa': 3.5}}, student_id='', cgpa=3.5)
    assert type(result).__name__ == 'tuple'

def test_update_cgpa_06_missing_value_student_id():
    result = update_cgpa(students={'STU001': {'cgpa': 3.5}}, student_id='__missing__', cgpa=3.5)
    assert type(result).__name__ == 'tuple'

def test_update_cgpa_07_none_input_student_id():
    result = update_cgpa(students={'STU001': {'cgpa': 3.5}}, student_id=None, cgpa=3.5)
    assert type(result).__name__ == 'tuple'

def test_update_cgpa_08_alternate_value_student_id():
    result = update_cgpa(students={'STU001': {'cgpa': 3.5}}, student_id='STU001_edge', cgpa=3.5)
    assert type(result).__name__ == 'tuple'

def test_update_cgpa_09_zero_cgpa():
    result = update_cgpa(students={'STU001': {'cgpa': 3.5}}, student_id='STU001', cgpa=0)
    assert type(result).__name__ == 'tuple'

def test_update_cgpa_10_one_cgpa():
    result = update_cgpa(students={'STU001': {'cgpa': 3.5}}, student_id='STU001', cgpa=1)
    assert type(result).__name__ == 'tuple'
