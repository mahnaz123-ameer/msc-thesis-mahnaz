from attendance import get_students_below_threshold
import json
import pytest


def test_get_students_below_threshold_01_normal_example():
    result = get_students_below_threshold(records={'STU001': {'COU001': {'key1': 'present'}}}, course_id='COU001')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_students_below_threshold_02_empty_records():
    result = get_students_below_threshold(records={}, course_id='COU001')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_students_below_threshold_03_none_input_records():
    with pytest.raises(TypeError):
        get_students_below_threshold(records=None, course_id='COU001')

def test_get_students_below_threshold_04_unmatched_key_records():
    with pytest.raises(TypeError):
        get_students_below_threshold(records={'__edge__': 1}, course_id='COU001')

def test_get_students_below_threshold_05_empty_string_course_id():
    result = get_students_below_threshold(records={'STU001': {'COU001': {'key1': 'present'}}}, course_id='')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[["STU001", 0.0]]'

def test_get_students_below_threshold_06_missing_value_course_id():
    result = get_students_below_threshold(records={'STU001': {'COU001': {'key1': 'present'}}}, course_id='__missing__')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[["STU001", 0.0]]'

def test_get_students_below_threshold_07_none_input_course_id():
    result = get_students_below_threshold(records={'STU001': {'COU001': {'key1': 'present'}}}, course_id=None)
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[["STU001", 0.0]]'

def test_get_students_below_threshold_08_alternate_value_course_id():
    result = get_students_below_threshold(records={'STU001': {'COU001': {'key1': 'present'}}}, course_id='COU001_edge')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[["STU001", 0.0]]'

def test_get_students_below_threshold_09_zero_min_percent():
    result = get_students_below_threshold(records={'STU001': {'COU001': {'key1': 'present'}}}, course_id='COU001', min_percent=0)
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_students_below_threshold_10_one_min_percent():
    result = get_students_below_threshold(records={'STU001': {'COU001': {'key1': 'present'}}}, course_id='COU001', min_percent=1)
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'
