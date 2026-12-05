from attendance import calculate_attendance_percentage
import json
import pytest


def test_calculate_attendance_percentage_01_normal_example():
    result = calculate_attendance_percentage(records={'STU001': {'COU001': {'key1': 'present'}}}, student_id='STU001', course_id='COU001')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '100.0'

def test_calculate_attendance_percentage_02_empty_records():
    result = calculate_attendance_percentage(records={}, student_id='STU001', course_id='COU001')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_attendance_percentage_03_none_input_records():
    with pytest.raises(TypeError):
        calculate_attendance_percentage(records=None, student_id='STU001', course_id='COU001')

def test_calculate_attendance_percentage_04_unmatched_key_records():
    result = calculate_attendance_percentage(records={'__edge__': 1}, student_id='STU001', course_id='COU001')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_attendance_percentage_05_empty_string_student_id():
    result = calculate_attendance_percentage(records={'STU001': {'COU001': {'key1': 'present'}}}, student_id='', course_id='COU001')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_attendance_percentage_06_missing_value_student_id():
    result = calculate_attendance_percentage(records={'STU001': {'COU001': {'key1': 'present'}}}, student_id='__missing__', course_id='COU001')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_attendance_percentage_07_none_input_student_id():
    result = calculate_attendance_percentage(records={'STU001': {'COU001': {'key1': 'present'}}}, student_id=None, course_id='COU001')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_attendance_percentage_08_alternate_value_student_id():
    result = calculate_attendance_percentage(records={'STU001': {'COU001': {'key1': 'present'}}}, student_id='STU001_edge', course_id='COU001')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_attendance_percentage_09_empty_string_course_id():
    result = calculate_attendance_percentage(records={'STU001': {'COU001': {'key1': 'present'}}}, student_id='STU001', course_id='')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_attendance_percentage_10_missing_value_course_id():
    result = calculate_attendance_percentage(records={'STU001': {'COU001': {'key1': 'present'}}}, student_id='STU001', course_id='__missing__')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'
