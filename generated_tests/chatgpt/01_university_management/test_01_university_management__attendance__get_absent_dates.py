from attendance import get_absent_dates
import json
import pytest


def test_get_absent_dates_01_normal_example():
    result = get_absent_dates(records={'STU001': {'COU001': {'key1': 'absent'}}}, student_id='STU001', course_id='COU001')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '["key1"]'

def test_get_absent_dates_02_empty_records():
    result = get_absent_dates(records={}, student_id='STU001', course_id='COU001')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_absent_dates_03_none_input_records():
    with pytest.raises(TypeError):
        get_absent_dates(records=None, student_id='STU001', course_id='COU001')

def test_get_absent_dates_04_unmatched_key_records():
    result = get_absent_dates(records={'__edge__': 1}, student_id='STU001', course_id='COU001')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_absent_dates_05_empty_string_student_id():
    result = get_absent_dates(records={'STU001': {'COU001': {'key1': 'absent'}}}, student_id='', course_id='COU001')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_absent_dates_06_missing_value_student_id():
    result = get_absent_dates(records={'STU001': {'COU001': {'key1': 'absent'}}}, student_id='__missing__', course_id='COU001')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_absent_dates_07_none_input_student_id():
    result = get_absent_dates(records={'STU001': {'COU001': {'key1': 'absent'}}}, student_id=None, course_id='COU001')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_absent_dates_08_alternate_value_student_id():
    result = get_absent_dates(records={'STU001': {'COU001': {'key1': 'absent'}}}, student_id='STU001_edge', course_id='COU001')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_absent_dates_09_empty_string_course_id():
    result = get_absent_dates(records={'STU001': {'COU001': {'key1': 'absent'}}}, student_id='STU001', course_id='')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_absent_dates_10_missing_value_course_id():
    result = get_absent_dates(records={'STU001': {'COU001': {'key1': 'absent'}}}, student_id='STU001', course_id='__missing__')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'
