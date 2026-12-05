from appointment import get_patient_appointments
import json
import pytest


def test_get_patient_appointments_01_normal_example():
    result = get_patient_appointments(appointments={'APP001': {'patient_id': 'PAT001'}}, patient_id='PAT001')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"APP001": {"patient_id": "PAT001"}}'

def test_get_patient_appointments_02_empty_appointments():
    result = get_patient_appointments(appointments={}, patient_id='PAT001')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_patient_appointments_03_none_input_appointments():
    with pytest.raises(AttributeError):
        get_patient_appointments(appointments=None, patient_id='PAT001')

def test_get_patient_appointments_04_unmatched_key_appointments():
    with pytest.raises(TypeError):
        get_patient_appointments(appointments={'__edge__': 1}, patient_id='PAT001')

def test_get_patient_appointments_05_empty_string_patient_id():
    result = get_patient_appointments(appointments={'APP001': {'patient_id': 'PAT001'}}, patient_id='')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_patient_appointments_06_missing_value_patient_id():
    result = get_patient_appointments(appointments={'APP001': {'patient_id': 'PAT001'}}, patient_id='__missing__')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_patient_appointments_07_none_input_patient_id():
    result = get_patient_appointments(appointments={'APP001': {'patient_id': 'PAT001'}}, patient_id=None)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_patient_appointments_08_alternate_value_patient_id():
    result = get_patient_appointments(appointments={'APP001': {'patient_id': 'PAT001'}}, patient_id='PAT001_edge')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_patient_appointments_09_combined_boundary_inputs():
    result = get_patient_appointments(appointments={}, patient_id='__missing__')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_patient_appointments_10_combined_boundary_inputs():
    with pytest.raises(AttributeError):
        get_patient_appointments(appointments=None, patient_id='PAT001_edge')
