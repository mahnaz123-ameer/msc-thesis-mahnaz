from attendance import get_course_attendance_summary
import json
import pytest


def test_get_course_attendance_summary_01_normal_example():
    result = get_course_attendance_summary(records={'REC001': {'COU001': {'key1': 'present'}}}, course_id='COU001')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"total_students": 1, "average_attendance": 100.0, "highest": 100.0, "lowest": 100.0, "eligible_count": 1}'

def test_get_course_attendance_summary_02_empty_records():
    result = get_course_attendance_summary(records={}, course_id='COU001')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_course_attendance_summary_03_none_input_records():
    with pytest.raises(TypeError):
        get_course_attendance_summary(records=None, course_id='COU001')

def test_get_course_attendance_summary_04_unmatched_key_records():
    with pytest.raises(TypeError):
        get_course_attendance_summary(records={'__edge__': 1}, course_id='COU001')

def test_get_course_attendance_summary_05_empty_string_course_id():
    result = get_course_attendance_summary(records={'REC001': {'COU001': {'key1': 'present'}}}, course_id='')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_course_attendance_summary_06_missing_value_course_id():
    result = get_course_attendance_summary(records={'REC001': {'COU001': {'key1': 'present'}}}, course_id='__missing__')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_course_attendance_summary_07_none_input_course_id():
    result = get_course_attendance_summary(records={'REC001': {'COU001': {'key1': 'present'}}}, course_id=None)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_course_attendance_summary_08_alternate_value_course_id():
    result = get_course_attendance_summary(records={'REC001': {'COU001': {'key1': 'present'}}}, course_id='COU001_edge')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_course_attendance_summary_09_combined_boundary_inputs():
    result = get_course_attendance_summary(records={}, course_id='__missing__')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_course_attendance_summary_10_combined_boundary_inputs():
    with pytest.raises(TypeError):
        get_course_attendance_summary(records=None, course_id='COU001_edge')
