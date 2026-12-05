from student import update_student_year
import json
import pytest


def test_update_student_year_01_normal_example():
    result = update_student_year(students={'STU001': {'year': 2026}}, student_id='STU001', new_year=6)
    assert type(result).__name__ == 'tuple'

def test_update_student_year_02_empty_students():
    result = update_student_year(students={}, student_id='STU001', new_year=6)
    assert type(result).__name__ == 'tuple'

def test_update_student_year_03_none_input_students():
    with pytest.raises(TypeError):
        update_student_year(students=None, student_id='STU001', new_year=6)

def test_update_student_year_04_unmatched_key_students():
    result = update_student_year(students={'__edge__': 1}, student_id='STU001', new_year=6)
    assert type(result).__name__ == 'tuple'

def test_update_student_year_05_empty_string_student_id():
    result = update_student_year(students={'STU001': {'year': 2026}}, student_id='', new_year=6)
    assert type(result).__name__ == 'tuple'

def test_update_student_year_06_missing_value_student_id():
    result = update_student_year(students={'STU001': {'year': 2026}}, student_id='__missing__', new_year=6)
    assert type(result).__name__ == 'tuple'

def test_update_student_year_07_none_input_student_id():
    result = update_student_year(students={'STU001': {'year': 2026}}, student_id=None, new_year=6)
    assert type(result).__name__ == 'tuple'

def test_update_student_year_08_alternate_value_student_id():
    result = update_student_year(students={'STU001': {'year': 2026}}, student_id='STU001_edge', new_year=6)
    assert type(result).__name__ == 'tuple'

def test_update_student_year_09_new_year():
    result = update_student_year(students={'STU001': {'year': 2026}}, student_id='STU001', new_year=2026)
    assert type(result).__name__ == 'tuple'

def test_update_student_year_10_zero_new_year():
    result = update_student_year(students={'STU001': {'year': 2026}}, student_id='STU001', new_year=0)
    assert type(result).__name__ == 'tuple'
