from student import transfer_student_program
import json
import pytest


def test_transfer_student_program_01_normal_example():
    result = transfer_student_program(students={'STU001': {'program': 'sample'}}, student_id='STU001', new_program='sample')
    assert type(result).__name__ == 'tuple'

def test_transfer_student_program_02_empty_students():
    result = transfer_student_program(students={}, student_id='STU001', new_program='sample')
    assert type(result).__name__ == 'tuple'

def test_transfer_student_program_03_none_input_students():
    with pytest.raises(TypeError):
        transfer_student_program(students=None, student_id='STU001', new_program='sample')

def test_transfer_student_program_04_unmatched_key_students():
    result = transfer_student_program(students={'__edge__': 1}, student_id='STU001', new_program='sample')
    assert type(result).__name__ == 'tuple'

def test_transfer_student_program_05_empty_string_student_id():
    result = transfer_student_program(students={'STU001': {'program': 'sample'}}, student_id='', new_program='sample')
    assert type(result).__name__ == 'tuple'


def test_transfer_student_program_07_none_input_student_id():
    result = transfer_student_program(students={'STU001': {'program': 'sample'}}, student_id=None, new_program='sample')
    assert type(result).__name__ == 'tuple'


def test_transfer_student_program_09_empty_string_new_program():
    result = transfer_student_program(students={'STU001': {'program': 'sample'}}, student_id='STU001', new_program='')
    assert type(result).__name__ == 'tuple'

