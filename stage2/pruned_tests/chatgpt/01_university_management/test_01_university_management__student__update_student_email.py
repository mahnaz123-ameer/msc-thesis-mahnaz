from student import update_student_email
import json
import pytest


def test_update_student_email_01_normal_example():
    result = update_student_email(students={'STU001': {'email': 'alice@example.com'}}, student_id='STU001', new_email='alice@example.com')
    assert type(result).__name__ == 'tuple'

def test_update_student_email_02_empty_students():
    result = update_student_email(students={}, student_id='STU001', new_email='alice@example.com')
    assert type(result).__name__ == 'tuple'

def test_update_student_email_03_none_input_students():
    with pytest.raises(TypeError):
        update_student_email(students=None, student_id='STU001', new_email='alice@example.com')

def test_update_student_email_04_unmatched_key_students():
    result = update_student_email(students={'__edge__': 1}, student_id='STU001', new_email='alice@example.com')
    assert type(result).__name__ == 'tuple'

def test_update_student_email_05_empty_string_student_id():
    result = update_student_email(students={'STU001': {'email': 'alice@example.com'}}, student_id='', new_email='alice@example.com')
    assert type(result).__name__ == 'tuple'

def test_update_student_email_06_missing_value_student_id():
    result = update_student_email(students={'STU001': {'email': 'alice@example.com'}}, student_id='__missing__', new_email='alice@example.com')
    assert type(result).__name__ == 'tuple'

def test_update_student_email_07_none_input_student_id():
    result = update_student_email(students={'STU001': {'email': 'alice@example.com'}}, student_id=None, new_email='alice@example.com')
    assert type(result).__name__ == 'tuple'

def test_update_student_email_08_alternate_value_student_id():
    result = update_student_email(students={'STU001': {'email': 'alice@example.com'}}, student_id='STU001_edge', new_email='alice@example.com')
    assert type(result).__name__ == 'tuple'

def test_update_student_email_09_empty_string_new_email():
    result = update_student_email(students={'STU001': {'email': 'alice@example.com'}}, student_id='STU001', new_email='')
    assert type(result).__name__ == 'tuple'

def test_update_student_email_10_missing_value_new_email():
    result = update_student_email(students={'STU001': {'email': 'alice@example.com'}}, student_id='STU001', new_email='__missing__')
    assert type(result).__name__ == 'tuple'
