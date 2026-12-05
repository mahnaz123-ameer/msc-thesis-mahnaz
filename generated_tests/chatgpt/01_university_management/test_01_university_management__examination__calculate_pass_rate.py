from examination import calculate_pass_rate
import json
import pytest


def test_calculate_pass_rate_01_normal_example():
    result = calculate_pass_rate(exams={'EXA001': {'results': []}}, exam_id='EXA001')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_pass_rate_02_empty_exams():
    result = calculate_pass_rate(exams={}, exam_id='EXA001')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_pass_rate_03_none_input_exams():
    with pytest.raises(TypeError):
        calculate_pass_rate(exams=None, exam_id='EXA001')

def test_calculate_pass_rate_04_unmatched_key_exams():
    result = calculate_pass_rate(exams={'__edge__': 1}, exam_id='EXA001')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_pass_rate_05_empty_string_exam_id():
    result = calculate_pass_rate(exams={'EXA001': {'results': []}}, exam_id='')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_pass_rate_06_missing_value_exam_id():
    result = calculate_pass_rate(exams={'EXA001': {'results': []}}, exam_id='__missing__')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_pass_rate_07_none_input_exam_id():
    result = calculate_pass_rate(exams={'EXA001': {'results': []}}, exam_id=None)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_pass_rate_08_alternate_value_exam_id():
    result = calculate_pass_rate(exams={'EXA001': {'results': []}}, exam_id='EXA001_edge')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_pass_rate_09_passing_marks():
    result = calculate_pass_rate(exams={'EXA001': {'results': []}}, exam_id='EXA001', passing_marks=85)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_pass_rate_10_zero_passing_marks():
    result = calculate_pass_rate(exams={'EXA001': {'results': []}}, exam_id='EXA001', passing_marks=0)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'
