from attendance import get_overall_attendance
import json
import pytest


def test_get_overall_attendance_01_normal_example():
    result = get_overall_attendance(records={'STU001': {'COU001': {'key1': 'present'}}}, student_id='STU001')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '100.0'

def test_get_overall_attendance_02_empty_records():
    result = get_overall_attendance(records={}, student_id='STU001')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_get_overall_attendance_03_none_input_records():
    with pytest.raises(TypeError):
        get_overall_attendance(records=None, student_id='STU001')

def test_get_overall_attendance_04_unmatched_key_records():
    result = get_overall_attendance(records={'__edge__': 1}, student_id='STU001')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_get_overall_attendance_05_empty_string_student_id():
    result = get_overall_attendance(records={'STU001': {'COU001': {'key1': 'present'}}}, student_id='')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_get_overall_attendance_06_missing_value_student_id():
    result = get_overall_attendance(records={'STU001': {'COU001': {'key1': 'present'}}}, student_id='__missing__')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_get_overall_attendance_07_none_input_student_id():
    result = get_overall_attendance(records={'STU001': {'COU001': {'key1': 'present'}}}, student_id=None)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_get_overall_attendance_08_alternate_value_student_id():
    result = get_overall_attendance(records={'STU001': {'COU001': {'key1': 'present'}}}, student_id='STU001_edge')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_get_overall_attendance_09_combined_boundary_inputs():
    result = get_overall_attendance(records={}, student_id='__missing__')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_get_overall_attendance_10_combined_boundary_inputs():
    with pytest.raises(TypeError):
        get_overall_attendance(records=None, student_id='STU001_edge')
