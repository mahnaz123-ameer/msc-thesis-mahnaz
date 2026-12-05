from examination import schedule_exam
import json
import pytest


def test_schedule_exam_01_normal_example():
    result = schedule_exam(exams={}, exam_id='EXA001', course_id='COU001', date='2026-01-15', duration_mins=10, room='sample')
    assert type(result).__name__ == 'tuple'

def test_schedule_exam_02_none_input_exams():
    with pytest.raises(TypeError):
        schedule_exam(exams=None, exam_id='EXA001', course_id='COU001', date='2026-01-15', duration_mins=10, room='sample')

def test_schedule_exam_03_unmatched_key_exams():
    result = schedule_exam(exams={'__edge__': 1}, exam_id='EXA001', course_id='COU001', date='2026-01-15', duration_mins=10, room='sample')
    assert type(result).__name__ == 'tuple'

def test_schedule_exam_04_empty_string_exam_id():
    result = schedule_exam(exams={}, exam_id='', course_id='COU001', date='2026-01-15', duration_mins=10, room='sample')
    assert type(result).__name__ == 'tuple'

def test_schedule_exam_05_missing_value_exam_id():
    result = schedule_exam(exams={}, exam_id='__missing__', course_id='COU001', date='2026-01-15', duration_mins=10, room='sample')
    assert type(result).__name__ == 'tuple'

def test_schedule_exam_06_none_input_exam_id():
    result = schedule_exam(exams={}, exam_id=None, course_id='COU001', date='2026-01-15', duration_mins=10, room='sample')
    assert type(result).__name__ == 'tuple'

def test_schedule_exam_07_alternate_value_exam_id():
    result = schedule_exam(exams={}, exam_id='EXA001_edge', course_id='COU001', date='2026-01-15', duration_mins=10, room='sample')
    assert type(result).__name__ == 'tuple'

def test_schedule_exam_08_empty_string_course_id():
    result = schedule_exam(exams={}, exam_id='EXA001', course_id='', date='2026-01-15', duration_mins=10, room='sample')
    assert type(result).__name__ == 'tuple'

def test_schedule_exam_09_missing_value_course_id():
    result = schedule_exam(exams={}, exam_id='EXA001', course_id='__missing__', date='2026-01-15', duration_mins=10, room='sample')
    assert type(result).__name__ == 'tuple'

def test_schedule_exam_10_none_input_course_id():
    result = schedule_exam(exams={}, exam_id='EXA001', course_id=None, date='2026-01-15', duration_mins=10, room='sample')
    assert type(result).__name__ == 'tuple'
