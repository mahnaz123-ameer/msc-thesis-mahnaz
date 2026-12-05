from patient import get_patients_by_ward
import json
import pytest


def test_get_patients_by_ward_01_normal_example():
    result = get_patients_by_ward(patients={'PAT001': {'ward': 'sample'}}, ward='sample')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"PAT001": {"ward": "sample"}}'

def test_get_patients_by_ward_02_empty_patients():
    result = get_patients_by_ward(patients={}, ward='sample')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_patients_by_ward_03_none_input_patients():
    with pytest.raises(AttributeError):
        get_patients_by_ward(patients=None, ward='sample')

def test_get_patients_by_ward_04_unmatched_key_patients():
    with pytest.raises(AttributeError):
        get_patients_by_ward(patients={'__edge__': 1}, ward='sample')

def test_get_patients_by_ward_05_empty_string_ward():
    result = get_patients_by_ward(patients={'PAT001': {'ward': 'sample'}}, ward='')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_patients_by_ward_06_missing_value_ward():
    result = get_patients_by_ward(patients={'PAT001': {'ward': 'sample'}}, ward='__missing__')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_patients_by_ward_07_none_input_ward():
    result = get_patients_by_ward(patients={'PAT001': {'ward': 'sample'}}, ward=None)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_patients_by_ward_08_alternate_value_ward():
    result = get_patients_by_ward(patients={'PAT001': {'ward': 'sample'}}, ward='sample_edge')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_patients_by_ward_09_combined_boundary_inputs():
    result = get_patients_by_ward(patients={}, ward='__missing__')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_patients_by_ward_10_combined_boundary_inputs():
    with pytest.raises(AttributeError):
        get_patients_by_ward(patients=None, ward='sample_edge')
