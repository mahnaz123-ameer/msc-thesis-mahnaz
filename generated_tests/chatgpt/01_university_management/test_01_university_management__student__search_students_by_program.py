from student import search_students_by_program
import json
import pytest


def test_search_students_by_program_01_normal_example():
    result = search_students_by_program(students={'STU001': {'program': 'sample'}}, program='sample')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"STU001": {"program": "sample"}}'

def test_search_students_by_program_02_empty_students():
    result = search_students_by_program(students={}, program='sample')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_search_students_by_program_03_none_input_students():
    with pytest.raises(AttributeError):
        search_students_by_program(students=None, program='sample')

def test_search_students_by_program_04_unmatched_key_students():
    with pytest.raises(TypeError):
        search_students_by_program(students={'__edge__': 1}, program='sample')

def test_search_students_by_program_05_empty_string_program():
    result = search_students_by_program(students={'STU001': {'program': 'sample'}}, program='')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_search_students_by_program_06_missing_value_program():
    result = search_students_by_program(students={'STU001': {'program': 'sample'}}, program='__missing__')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_search_students_by_program_07_none_input_program():
    with pytest.raises(AttributeError):
        search_students_by_program(students={'STU001': {'program': 'sample'}}, program=None)

def test_search_students_by_program_08_alternate_value_program():
    result = search_students_by_program(students={'STU001': {'program': 'sample'}}, program='sample_edge')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_search_students_by_program_09_combined_boundary_inputs():
    result = search_students_by_program(students={}, program='__missing__')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_search_students_by_program_10_combined_boundary_inputs():
    with pytest.raises(AttributeError):
        search_students_by_program(students=None, program='sample_edge')
