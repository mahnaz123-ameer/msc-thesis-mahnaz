from attendance import get_absent_students_on_date
import json
import pytest


def test_get_absent_students_on_date_01_normal_example():
    result = get_absent_students_on_date(records={'REC001': {'COU001': {'2026-01-15': 'absent'}}}, course_id='COU001', date='2026-01-15')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '["REC001"]'

def test_get_absent_students_on_date_02_empty_records():
    result = get_absent_students_on_date(records={}, course_id='COU001', date='2026-01-15')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_absent_students_on_date_03_none_input_records():
    with pytest.raises(AttributeError):
        get_absent_students_on_date(records=None, course_id='COU001', date='2026-01-15')

def test_get_absent_students_on_date_04_unmatched_key_records():
    with pytest.raises(TypeError):
        get_absent_students_on_date(records={'__edge__': 1}, course_id='COU001', date='2026-01-15')

def test_get_absent_students_on_date_05_empty_string_course_id():
    result = get_absent_students_on_date(records={'REC001': {'COU001': {'2026-01-15': 'absent'}}}, course_id='', date='2026-01-15')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_absent_students_on_date_06_missing_value_course_id():
    result = get_absent_students_on_date(records={'REC001': {'COU001': {'2026-01-15': 'absent'}}}, course_id='__missing__', date='2026-01-15')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_absent_students_on_date_07_none_input_course_id():
    result = get_absent_students_on_date(records={'REC001': {'COU001': {'2026-01-15': 'absent'}}}, course_id=None, date='2026-01-15')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_absent_students_on_date_08_alternate_value_course_id():
    result = get_absent_students_on_date(records={'REC001': {'COU001': {'2026-01-15': 'absent'}}}, course_id='COU001_edge', date='2026-01-15')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_absent_students_on_date_09_empty_string_date():
    result = get_absent_students_on_date(records={'REC001': {'COU001': {'2026-01-15': 'absent'}}}, course_id='COU001', date='')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_absent_students_on_date_10_missing_value_date():
    result = get_absent_students_on_date(records={'REC001': {'COU001': {'2026-01-15': 'absent'}}}, course_id='COU001', date='__missing__')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'
