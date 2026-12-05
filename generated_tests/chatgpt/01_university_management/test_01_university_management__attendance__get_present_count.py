from attendance import get_present_count
import json
import pytest


def test_get_present_count_01_normal_example():
    result = get_present_count(records={'STU001': {'COU001': {'key1': 'present'}}}, student_id='STU001', course_id='COU001')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1'

def test_get_present_count_02_empty_records():
    result = get_present_count(records={}, student_id='STU001', course_id='COU001')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_get_present_count_03_none_input_records():
    with pytest.raises(TypeError):
        get_present_count(records=None, student_id='STU001', course_id='COU001')

def test_get_present_count_04_unmatched_key_records():
    result = get_present_count(records={'__edge__': 1}, student_id='STU001', course_id='COU001')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_get_present_count_05_empty_string_student_id():
    result = get_present_count(records={'STU001': {'COU001': {'key1': 'present'}}}, student_id='', course_id='COU001')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_get_present_count_06_missing_value_student_id():
    result = get_present_count(records={'STU001': {'COU001': {'key1': 'present'}}}, student_id='__missing__', course_id='COU001')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_get_present_count_07_none_input_student_id():
    result = get_present_count(records={'STU001': {'COU001': {'key1': 'present'}}}, student_id=None, course_id='COU001')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_get_present_count_08_alternate_value_student_id():
    result = get_present_count(records={'STU001': {'COU001': {'key1': 'present'}}}, student_id='STU001_edge', course_id='COU001')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_get_present_count_09_empty_string_course_id():
    result = get_present_count(records={'STU001': {'COU001': {'key1': 'present'}}}, student_id='STU001', course_id='')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_get_present_count_10_missing_value_course_id():
    result = get_present_count(records={'STU001': {'COU001': {'key1': 'present'}}}, student_id='STU001', course_id='__missing__')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'
