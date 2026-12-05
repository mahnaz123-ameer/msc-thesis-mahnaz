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

def test_get_total_active_students_additional_05_alternate_mapping_students():
    with pytest.raises(TypeError):
        get_total_active_students(students={'__case_0__': 0})

def test_get_total_active_students_additional_06_alternate_mapping_students():
    with pytest.raises(TypeError):
        get_total_active_students(students={'__case_1__': 1})

def test_get_total_active_students_additional_07_alternate_mapping_students():
    with pytest.raises(TypeError):
        get_total_active_students(students={'__case_2__': 2})

def test_get_total_active_students_additional_08_alternate_mapping_students():
    with pytest.raises(TypeError):
        get_total_active_students(students={'__case_3__': 3})

def test_get_total_active_students_additional_09_alternate_mapping_students():
    with pytest.raises(TypeError):
        get_total_active_students(students={'__case_4__': 4})

def test_get_total_active_students_additional_10_alternate_mapping_students():
    with pytest.raises(TypeError):
        get_total_active_students(students={'__case_5__': 5})
