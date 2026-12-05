from courses import get_active_courses
import json
import pytest


def test_get_active_courses_01_normal_example():
    result = get_active_courses(courses={'COU001': {'active': True}})
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"COU001": {"active": true}}'

def test_get_active_courses_02_empty_courses():
    result = get_active_courses(courses={})
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_active_courses_03_none_input_courses():
    with pytest.raises(AttributeError):
        get_active_courses(courses=None)

def test_get_active_courses_04_unmatched_key_courses():
    with pytest.raises(TypeError):
        get_active_courses(courses={'__edge__': 1})

def test_get_active_courses_additional_05_alternate_mapping_courses():
    with pytest.raises(TypeError):
        get_active_courses(courses={'__case_0__': 0})

def test_get_active_courses_additional_06_alternate_mapping_courses():
    with pytest.raises(TypeError):
        get_active_courses(courses={'__case_1__': 1})

def test_get_active_courses_additional_07_alternate_mapping_courses():
    with pytest.raises(TypeError):
        get_active_courses(courses={'__case_2__': 2})

def test_get_active_courses_additional_08_alternate_mapping_courses():
    with pytest.raises(TypeError):
        get_active_courses(courses={'__case_3__': 3})

def test_get_active_courses_additional_09_alternate_mapping_courses():
    with pytest.raises(TypeError):
        get_active_courses(courses={'__case_4__': 4})

def test_get_active_courses_additional_10_alternate_mapping_courses():
    with pytest.raises(TypeError):
        get_active_courses(courses={'__case_5__': 5})
