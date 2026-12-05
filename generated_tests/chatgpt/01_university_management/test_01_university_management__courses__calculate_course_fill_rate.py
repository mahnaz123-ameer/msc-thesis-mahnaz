from courses import calculate_course_fill_rate
import json
import pytest


def test_calculate_course_fill_rate_01_normal_example():
    result = calculate_course_fill_rate(courses={'COU001': {'max_students': 10, 'enrolled': []}}, course_id='COU001')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_course_fill_rate_02_empty_courses():
    result = calculate_course_fill_rate(courses={}, course_id='COU001')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_course_fill_rate_03_none_input_courses():
    with pytest.raises(TypeError):
        calculate_course_fill_rate(courses=None, course_id='COU001')

def test_calculate_course_fill_rate_04_unmatched_key_courses():
    result = calculate_course_fill_rate(courses={'__edge__': 1}, course_id='COU001')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_course_fill_rate_05_empty_string_course_id():
    result = calculate_course_fill_rate(courses={'COU001': {'max_students': 10, 'enrolled': []}}, course_id='')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_course_fill_rate_06_missing_value_course_id():
    result = calculate_course_fill_rate(courses={'COU001': {'max_students': 10, 'enrolled': []}}, course_id='__missing__')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_course_fill_rate_07_none_input_course_id():
    result = calculate_course_fill_rate(courses={'COU001': {'max_students': 10, 'enrolled': []}}, course_id=None)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_course_fill_rate_08_alternate_value_course_id():
    result = calculate_course_fill_rate(courses={'COU001': {'max_students': 10, 'enrolled': []}}, course_id='COU001_edge')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_course_fill_rate_09_combined_boundary_inputs():
    result = calculate_course_fill_rate(courses={}, course_id='__missing__')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_course_fill_rate_10_combined_boundary_inputs():
    with pytest.raises(TypeError):
        calculate_course_fill_rate(courses=None, course_id='COU001_edge')
