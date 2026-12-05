from attendance import calculate_shortage
import json
import pytest


def test_calculate_shortage_01_normal_example():
    result = calculate_shortage(records={'STU001': {'COU001': {'key1': 'present'}}}, student_id='STU001', course_id='COU001')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_shortage_02_empty_records():
    result = calculate_shortage(records={}, student_id='STU001', course_id='COU001')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_shortage_03_none_input_records():
    with pytest.raises(TypeError):
        calculate_shortage(records=None, student_id='STU001', course_id='COU001')

def test_calculate_shortage_04_unmatched_key_records():
    result = calculate_shortage(records={'__edge__': 1}, student_id='STU001', course_id='COU001')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_shortage_05_empty_string_student_id():
    result = calculate_shortage(records={'STU001': {'COU001': {'key1': 'present'}}}, student_id='', course_id='COU001')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_shortage_06_missing_value_student_id():
    result = calculate_shortage(records={'STU001': {'COU001': {'key1': 'present'}}}, student_id='__missing__', course_id='COU001')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_shortage_07_none_input_student_id():
    result = calculate_shortage(records={'STU001': {'COU001': {'key1': 'present'}}}, student_id=None, course_id='COU001')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_shortage_08_alternate_value_student_id():
    result = calculate_shortage(records={'STU001': {'COU001': {'key1': 'present'}}}, student_id='STU001_edge', course_id='COU001')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_shortage_09_empty_string_course_id():
    result = calculate_shortage(records={'STU001': {'COU001': {'key1': 'present'}}}, student_id='STU001', course_id='')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_shortage_10_missing_value_course_id():
    result = calculate_shortage(records={'STU001': {'COU001': {'key1': 'present'}}}, student_id='STU001', course_id='__missing__')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'
