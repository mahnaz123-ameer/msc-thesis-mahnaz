from examination import get_exams_by_course
import json
import pytest


def test_get_exams_by_course_01_normal_example():
    result = get_exams_by_course(exams={'EXA001': {'course_id': 'COU001'}}, course_id='COU001')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"EXA001": {"course_id": "COU001"}}'

def test_get_exams_by_course_02_empty_exams():
    result = get_exams_by_course(exams={}, course_id='COU001')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_exams_by_course_03_none_input_exams():
    with pytest.raises(AttributeError):
        get_exams_by_course(exams=None, course_id='COU001')

def test_get_exams_by_course_04_unmatched_key_exams():
    with pytest.raises(TypeError):
        get_exams_by_course(exams={'__edge__': 1}, course_id='COU001')

def test_get_exams_by_course_05_empty_string_course_id():
    result = get_exams_by_course(exams={'EXA001': {'course_id': 'COU001'}}, course_id='')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_exams_by_course_06_missing_value_course_id():
    result = get_exams_by_course(exams={'EXA001': {'course_id': 'COU001'}}, course_id='__missing__')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_exams_by_course_07_none_input_course_id():
    result = get_exams_by_course(exams={'EXA001': {'course_id': 'COU001'}}, course_id=None)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_exams_by_course_08_alternate_value_course_id():
    result = get_exams_by_course(exams={'EXA001': {'course_id': 'COU001'}}, course_id='COU001_edge')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_exams_by_course_09_combined_boundary_inputs():
    result = get_exams_by_course(exams={}, course_id='__missing__')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_exams_by_course_10_combined_boundary_inputs():
    with pytest.raises(AttributeError):
        get_exams_by_course(exams=None, course_id='COU001_edge')
