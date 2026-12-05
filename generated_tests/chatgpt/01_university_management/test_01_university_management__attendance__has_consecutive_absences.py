from attendance import has_consecutive_absences
import json
import pytest


def test_has_consecutive_absences_01_normal_example():
    result = has_consecutive_absences(records={'STU001': {'COU001': {'2026-01-15': 'absent'}}}, student_id='STU001', course_id='COU001')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_has_consecutive_absences_02_empty_records():
    result = has_consecutive_absences(records={}, student_id='STU001', course_id='COU001')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_has_consecutive_absences_03_none_input_records():
    with pytest.raises(TypeError):
        has_consecutive_absences(records=None, student_id='STU001', course_id='COU001')

def test_has_consecutive_absences_04_unmatched_key_records():
    result = has_consecutive_absences(records={'__edge__': 1}, student_id='STU001', course_id='COU001')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_has_consecutive_absences_05_empty_string_student_id():
    result = has_consecutive_absences(records={'STU001': {'COU001': {'2026-01-15': 'absent'}}}, student_id='', course_id='COU001')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_has_consecutive_absences_06_missing_value_student_id():
    result = has_consecutive_absences(records={'STU001': {'COU001': {'2026-01-15': 'absent'}}}, student_id='__missing__', course_id='COU001')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_has_consecutive_absences_07_none_input_student_id():
    result = has_consecutive_absences(records={'STU001': {'COU001': {'2026-01-15': 'absent'}}}, student_id=None, course_id='COU001')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_has_consecutive_absences_08_alternate_value_student_id():
    result = has_consecutive_absences(records={'STU001': {'COU001': {'2026-01-15': 'absent'}}}, student_id='STU001_edge', course_id='COU001')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_has_consecutive_absences_09_empty_string_course_id():
    result = has_consecutive_absences(records={'STU001': {'COU001': {'2026-01-15': 'absent'}}}, student_id='STU001', course_id='')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_has_consecutive_absences_10_missing_value_course_id():
    result = has_consecutive_absences(records={'STU001': {'COU001': {'2026-01-15': 'absent'}}}, student_id='STU001', course_id='__missing__')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'
