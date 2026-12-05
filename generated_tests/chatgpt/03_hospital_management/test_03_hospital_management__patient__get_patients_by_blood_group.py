from patient import get_patients_by_blood_group
import json
import pytest


def test_get_patients_by_blood_group_01_normal_example():
    result = get_patients_by_blood_group(patients={'PAT001': {'blood_group': 'A+'}}, blood_group='A+')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"PAT001": {"blood_group": "A+"}}'

def test_get_patients_by_blood_group_02_empty_patients():
    result = get_patients_by_blood_group(patients={}, blood_group='A+')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_patients_by_blood_group_03_none_input_patients():
    with pytest.raises(AttributeError):
        get_patients_by_blood_group(patients=None, blood_group='A+')

def test_get_patients_by_blood_group_04_unmatched_key_patients():
    with pytest.raises(TypeError):
        get_patients_by_blood_group(patients={'__edge__': 1}, blood_group='A+')

def test_get_patients_by_blood_group_05_empty_string_blood_group():
    result = get_patients_by_blood_group(patients={'PAT001': {'blood_group': 'A+'}}, blood_group='')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_patients_by_blood_group_06_missing_value_blood_group():
    result = get_patients_by_blood_group(patients={'PAT001': {'blood_group': 'A+'}}, blood_group='__missing__')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_patients_by_blood_group_07_none_input_blood_group():
    result = get_patients_by_blood_group(patients={'PAT001': {'blood_group': 'A+'}}, blood_group=None)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_patients_by_blood_group_08_alternate_value_blood_group():
    result = get_patients_by_blood_group(patients={'PAT001': {'blood_group': 'A+'}}, blood_group='A+_edge')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_patients_by_blood_group_09_combined_boundary_inputs():
    result = get_patients_by_blood_group(patients={}, blood_group='__missing__')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_patients_by_blood_group_10_combined_boundary_inputs():
    with pytest.raises(AttributeError):
        get_patients_by_blood_group(patients=None, blood_group='A+_edge')
