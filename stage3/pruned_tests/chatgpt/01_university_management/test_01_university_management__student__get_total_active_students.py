from student import get_total_active_students
import json
import pytest


def test_get_total_active_students_01_normal_example():
    result = get_total_active_students(students={'STU001': {'active': True}})
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1'

def test_get_total_active_students_02_empty_students():
    result = get_total_active_students(students={})
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_get_total_active_students_03_none_input_students():
    with pytest.raises(AttributeError):
        get_total_active_students(students=None)

def test_get_total_active_students_04_unmatched_key_students():
    with pytest.raises(TypeError):
        get_total_active_students(students={'__edge__': 1})






