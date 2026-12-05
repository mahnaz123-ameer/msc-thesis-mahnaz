from ward import get_wards_by_type
import json
import pytest


def test_get_wards_by_type_01_normal_example():
    result = get_wards_by_type(wards={'WAR001': {'type': 'standard'}}, ward_type='standard')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"WAR001": {"type": "standard"}}'

def test_get_wards_by_type_02_empty_wards():
    result = get_wards_by_type(wards={}, ward_type='standard')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_wards_by_type_03_none_input_wards():
    with pytest.raises(AttributeError):
        get_wards_by_type(wards=None, ward_type='standard')

def test_get_wards_by_type_04_unmatched_key_wards():
    with pytest.raises(TypeError):
        get_wards_by_type(wards={'__edge__': 1}, ward_type='standard')

def test_get_wards_by_type_05_empty_string_ward_type():
    result = get_wards_by_type(wards={'WAR001': {'type': 'standard'}}, ward_type='')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_wards_by_type_06_missing_value_ward_type():
    result = get_wards_by_type(wards={'WAR001': {'type': 'standard'}}, ward_type='__missing__')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_wards_by_type_07_none_input_ward_type():
    with pytest.raises(AttributeError):
        get_wards_by_type(wards={'WAR001': {'type': 'standard'}}, ward_type=None)

def test_get_wards_by_type_08_alternate_value_ward_type():
    result = get_wards_by_type(wards={'WAR001': {'type': 'standard'}}, ward_type='standard_edge')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_wards_by_type_09_combined_boundary_inputs():
    result = get_wards_by_type(wards={}, ward_type='__missing__')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_wards_by_type_10_combined_boundary_inputs():
    with pytest.raises(AttributeError):
        get_wards_by_type(wards=None, ward_type='standard_edge')
