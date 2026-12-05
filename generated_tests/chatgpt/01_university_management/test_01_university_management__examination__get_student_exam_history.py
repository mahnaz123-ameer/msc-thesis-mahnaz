from examination import get_student_exam_history
import json
import pytest


def test_get_student_exam_history_01_normal_example():
    result = get_student_exam_history(exams={'EXA001': {'results': {}, 'course_id': 'COU001', 'date': '2026-01-15'}}, student_id='STU001')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_student_exam_history_02_empty_exams():
    result = get_student_exam_history(exams={}, student_id='STU001')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_student_exam_history_03_none_input_exams():
    with pytest.raises(AttributeError):
        get_student_exam_history(exams=None, student_id='STU001')

def test_get_student_exam_history_04_unmatched_key_exams():
    with pytest.raises(TypeError):
        get_student_exam_history(exams={'__edge__': 1}, student_id='STU001')

def test_get_student_exam_history_05_empty_string_student_id():
    result = get_student_exam_history(exams={'EXA001': {'results': {}, 'course_id': 'COU001', 'date': '2026-01-15'}}, student_id='')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_student_exam_history_06_missing_value_student_id():
    result = get_student_exam_history(exams={'EXA001': {'results': {}, 'course_id': 'COU001', 'date': '2026-01-15'}}, student_id='__missing__')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_student_exam_history_07_none_input_student_id():
    result = get_student_exam_history(exams={'EXA001': {'results': {}, 'course_id': 'COU001', 'date': '2026-01-15'}}, student_id=None)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_student_exam_history_08_alternate_value_student_id():
    result = get_student_exam_history(exams={'EXA001': {'results': {}, 'course_id': 'COU001', 'date': '2026-01-15'}}, student_id='STU001_edge')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_student_exam_history_09_combined_boundary_inputs():
    result = get_student_exam_history(exams={}, student_id='__missing__')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_student_exam_history_10_combined_boundary_inputs():
    with pytest.raises(AttributeError):
        get_student_exam_history(exams=None, student_id='STU001_edge')
