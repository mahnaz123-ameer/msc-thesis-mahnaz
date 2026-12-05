from staff import get_staff_by_department
import json
import pytest


def test_get_staff_by_department_01_normal_example():
    result = get_staff_by_department(staff={'SI001': {'active': True, 'department': 'CSE'}}, department='CSE')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"SI001": {"active": true, "department": "CSE"}}'

def test_get_staff_by_department_02_empty_staff():
    result = get_staff_by_department(staff={}, department='CSE')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_staff_by_department_03_none_input_staff():
    with pytest.raises(AttributeError):
        get_staff_by_department(staff=None, department='CSE')

def test_get_staff_by_department_04_unmatched_key_staff():
    with pytest.raises(TypeError):
        get_staff_by_department(staff={'__edge__': 1}, department='CSE')

def test_get_staff_by_department_05_empty_string_department():
    result = get_staff_by_department(staff={'SI001': {'active': True, 'department': 'CSE'}}, department='')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_staff_by_department_06_missing_value_department():
    result = get_staff_by_department(staff={'SI001': {'active': True, 'department': 'CSE'}}, department='__missing__')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_staff_by_department_07_none_input_department():
    result = get_staff_by_department(staff={'SI001': {'active': True, 'department': 'CSE'}}, department=None)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_staff_by_department_08_alternate_value_department():
    result = get_staff_by_department(staff={'SI001': {'active': True, 'department': 'CSE'}}, department='CSE_edge')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_staff_by_department_09_combined_boundary_inputs():
    result = get_staff_by_department(staff={}, department='__missing__')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_staff_by_department_10_combined_boundary_inputs():
    with pytest.raises(AttributeError):
        get_staff_by_department(staff=None, department='CSE_edge')
