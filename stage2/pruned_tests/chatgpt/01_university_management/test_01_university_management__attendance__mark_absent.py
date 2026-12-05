from attendance import mark_absent
import json
import pytest


def test_mark_absent_01_normal_example():
    result = mark_absent(records={'STU001': {'COU001': {}}}, student_id='STU001', course_id='COU001', date='2026-01-15')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_mark_absent_02_empty_records():
    result = mark_absent(records={}, student_id='STU001', course_id='COU001', date='2026-01-15')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_mark_absent_03_none_input_records():
    with pytest.raises(TypeError):
        mark_absent(records=None, student_id='STU001', course_id='COU001', date='2026-01-15')

def test_mark_absent_04_unmatched_key_records():
    result = mark_absent(records={'__edge__': 1}, student_id='STU001', course_id='COU001', date='2026-01-15')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_mark_absent_05_empty_string_student_id():
    result = mark_absent(records={'STU001': {'COU001': {}}}, student_id='', course_id='COU001', date='2026-01-15')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_mark_absent_06_missing_value_student_id():
    result = mark_absent(records={'STU001': {'COU001': {}}}, student_id='__missing__', course_id='COU001', date='2026-01-15')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_mark_absent_07_none_input_student_id():
    result = mark_absent(records={'STU001': {'COU001': {}}}, student_id=None, course_id='COU001', date='2026-01-15')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_mark_absent_08_alternate_value_student_id():
    result = mark_absent(records={'STU001': {'COU001': {}}}, student_id='STU001_edge', course_id='COU001', date='2026-01-15')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_mark_absent_09_empty_string_course_id():
    result = mark_absent(records={'STU001': {'COU001': {}}}, student_id='STU001', course_id='', date='2026-01-15')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_mark_absent_10_missing_value_course_id():
    result = mark_absent(records={'STU001': {'COU001': {}}}, student_id='STU001', course_id='__missing__', date='2026-01-15')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'
