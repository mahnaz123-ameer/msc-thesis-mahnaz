from patient import add_allergy
import json
import pytest


def test_add_allergy_01_normal_example():
    result = add_allergy(patients={'PAT001': {'allergies': []}}, patient_id='PAT001', allergy='sample')
    assert type(result).__name__ == 'tuple'

def test_add_allergy_02_empty_patients():
    result = add_allergy(patients={}, patient_id='PAT001', allergy='sample')
    assert type(result).__name__ == 'tuple'

def test_add_allergy_03_none_input_patients():
    with pytest.raises(TypeError):
        add_allergy(patients=None, patient_id='PAT001', allergy='sample')

def test_add_allergy_04_unmatched_key_patients():
    result = add_allergy(patients={'__edge__': 1}, patient_id='PAT001', allergy='sample')
    assert type(result).__name__ == 'tuple'

def test_add_allergy_05_empty_string_patient_id():
    result = add_allergy(patients={'PAT001': {'allergies': []}}, patient_id='', allergy='sample')
    assert type(result).__name__ == 'tuple'

def test_add_allergy_06_missing_value_patient_id():
    result = add_allergy(patients={'PAT001': {'allergies': []}}, patient_id='__missing__', allergy='sample')
    assert type(result).__name__ == 'tuple'

def test_add_allergy_07_none_input_patient_id():
    result = add_allergy(patients={'PAT001': {'allergies': []}}, patient_id=None, allergy='sample')
    assert type(result).__name__ == 'tuple'

def test_add_allergy_08_alternate_value_patient_id():
    result = add_allergy(patients={'PAT001': {'allergies': []}}, patient_id='PAT001_edge', allergy='sample')
    assert type(result).__name__ == 'tuple'

def test_add_allergy_09_empty_string_allergy():
    result = add_allergy(patients={'PAT001': {'allergies': []}}, patient_id='PAT001', allergy='')
    assert type(result).__name__ == 'tuple'

def test_add_allergy_10_missing_value_allergy():
    result = add_allergy(patients={'PAT001': {'allergies': []}}, patient_id='PAT001', allergy='__missing__')
    assert type(result).__name__ == 'tuple'
