from patient import admit_patient
import json
import pytest


def test_admit_patient_01_normal_example():
    result = admit_patient(patients={'PAT001': {'admitted': False, 'ward': 'sample'}}, patient_id='PAT001', ward='sample')
    assert type(result).__name__ == 'tuple'

def test_admit_patient_02_empty_patients():
    result = admit_patient(patients={}, patient_id='PAT001', ward='sample')
    assert type(result).__name__ == 'tuple'

def test_admit_patient_03_none_input_patients():
    with pytest.raises(TypeError):
        admit_patient(patients=None, patient_id='PAT001', ward='sample')

def test_admit_patient_04_unmatched_key_patients():
    result = admit_patient(patients={'__edge__': 1}, patient_id='PAT001', ward='sample')
    assert type(result).__name__ == 'tuple'

def test_admit_patient_05_empty_string_patient_id():
    result = admit_patient(patients={'PAT001': {'admitted': False, 'ward': 'sample'}}, patient_id='', ward='sample')
    assert type(result).__name__ == 'tuple'


def test_admit_patient_07_none_input_patient_id():
    result = admit_patient(patients={'PAT001': {'admitted': False, 'ward': 'sample'}}, patient_id=None, ward='sample')
    assert type(result).__name__ == 'tuple'



