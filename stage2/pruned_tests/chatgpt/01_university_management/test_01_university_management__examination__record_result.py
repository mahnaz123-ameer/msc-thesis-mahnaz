from examination import record_result
import json
import pytest


def test_record_result_01_normal_example():
    result = record_result(exams={'EXA001': {'results': {}}}, exam_id='EXA001', student_id='STU001', marks=85)
    assert type(result).__name__ == 'tuple'

def test_record_result_02_empty_exams():
    result = record_result(exams={}, exam_id='EXA001', student_id='STU001', marks=85)
    assert type(result).__name__ == 'tuple'

def test_record_result_03_none_input_exams():
    with pytest.raises(TypeError):
        record_result(exams=None, exam_id='EXA001', student_id='STU001', marks=85)

def test_record_result_04_unmatched_key_exams():
    result = record_result(exams={'__edge__': 1}, exam_id='EXA001', student_id='STU001', marks=85)
    assert type(result).__name__ == 'tuple'

def test_record_result_05_empty_string_exam_id():
    result = record_result(exams={'EXA001': {'results': {}}}, exam_id='', student_id='STU001', marks=85)
    assert type(result).__name__ == 'tuple'

def test_record_result_06_missing_value_exam_id():
    result = record_result(exams={'EXA001': {'results': {}}}, exam_id='__missing__', student_id='STU001', marks=85)
    assert type(result).__name__ == 'tuple'

def test_record_result_07_none_input_exam_id():
    result = record_result(exams={'EXA001': {'results': {}}}, exam_id=None, student_id='STU001', marks=85)
    assert type(result).__name__ == 'tuple'

def test_record_result_08_alternate_value_exam_id():
    result = record_result(exams={'EXA001': {'results': {}}}, exam_id='EXA001_edge', student_id='STU001', marks=85)
    assert type(result).__name__ == 'tuple'

def test_record_result_09_empty_string_student_id():
    result = record_result(exams={'EXA001': {'results': {}}}, exam_id='EXA001', student_id='', marks=85)
    assert type(result).__name__ == 'tuple'

def test_record_result_10_missing_value_student_id():
    result = record_result(exams={'EXA001': {'results': {}}}, exam_id='EXA001', student_id='__missing__', marks=85)
    assert type(result).__name__ == 'tuple'
