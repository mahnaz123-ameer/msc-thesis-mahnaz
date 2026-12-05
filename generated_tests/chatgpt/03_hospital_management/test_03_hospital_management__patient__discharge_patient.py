from patient import discharge_patient
import json
import pytest


def test_discharge_patient_01_normal_example():
    result = discharge_patient(patients={'PAT001': {'admitted': True, 'ward': 'sample'}}, patient_id='PAT001')
    assert type(result).__name__ == 'tuple'

def test_discharge_patient_02_empty_patients():
    result = discharge_patient(patients={}, patient_id='PAT001')
    assert type(result).__name__ == 'tuple'

def test_discharge_patient_03_none_input_patients():
    with pytest.raises(TypeError):
        discharge_patient(patients=None, patient_id='PAT001')

def test_discharge_patient_04_unmatched_key_patients():
    result = discharge_patient(patients={'__edge__': 1}, patient_id='PAT001')
    assert type(result).__name__ == 'tuple'

def test_discharge_patient_05_empty_string_patient_id():
    result = discharge_patient(patients={'PAT001': {'admitted': True, 'ward': 'sample'}}, patient_id='')
    assert type(result).__name__ == 'tuple'

def test_discharge_patient_06_missing_value_patient_id():
    result = discharge_patient(patients={'PAT001': {'admitted': True, 'ward': 'sample'}}, patient_id='__missing__')
    assert type(result).__name__ == 'tuple'

def test_discharge_patient_07_none_input_patient_id():
    result = discharge_patient(patients={'PAT001': {'admitted': True, 'ward': 'sample'}}, patient_id=None)
    assert type(result).__name__ == 'tuple'

def test_discharge_patient_08_alternate_value_patient_id():
    result = discharge_patient(patients={'PAT001': {'admitted': True, 'ward': 'sample'}}, patient_id='PAT001_edge')
    assert type(result).__name__ == 'tuple'

def test_discharge_patient_09_combined_boundary_inputs():
    result = discharge_patient(patients={}, patient_id='__missing__')
    assert type(result).__name__ == 'tuple'

def test_discharge_patient_10_combined_boundary_inputs():
    with pytest.raises(TypeError):
        discharge_patient(patients=None, patient_id='PAT001_edge')
