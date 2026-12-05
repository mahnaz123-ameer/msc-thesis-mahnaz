from attendance import mark_late
import json
import pytest


def test_mark_late_01_normal_example():
    result = mark_late(records={'STU001': {'COU001': {}}}, student_id='STU001', course_id='COU001', date='2026-01-15')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_mark_late_02_empty_records():
    result = mark_late(records={}, student_id='STU001', course_id='COU001', date='2026-01-15')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_mark_late_03_none_input_records():
    with pytest.raises(TypeError):
        mark_late(records=None, student_id='STU001', course_id='COU001', date='2026-01-15')

def test_mark_late_04_unmatched_key_records():
    result = mark_late(records={'__edge__': 1}, student_id='STU001', course_id='COU001', date='2026-01-15')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_mark_late_05_empty_string_student_id():
    result = mark_late(records={'STU001': {'COU001': {}}}, student_id='', course_id='COU001', date='2026-01-15')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_mark_late_06_missing_value_student_id():
    result = mark_late(records={'STU001': {'COU001': {}}}, student_id='__missing__', course_id='COU001', date='2026-01-15')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_mark_late_07_none_input_student_id():
    result = mark_late(records={'STU001': {'COU001': {}}}, student_id=None, course_id='COU001', date='2026-01-15')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_mark_late_08_alternate_value_student_id():
    result = mark_late(records={'STU001': {'COU001': {}}}, student_id='STU001_edge', course_id='COU001', date='2026-01-15')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_mark_late_09_empty_string_course_id():
    result = mark_late(records={'STU001': {'COU001': {}}}, student_id='STU001', course_id='', date='2026-01-15')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_mark_late_10_missing_value_course_id():
    result = mark_late(records={'STU001': {'COU001': {}}}, student_id='STU001', course_id='__missing__', date='2026-01-15')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'
