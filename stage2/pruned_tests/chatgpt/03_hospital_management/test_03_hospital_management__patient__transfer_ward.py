from patient import transfer_ward
import json
import pytest


def test_transfer_ward_01_normal_example():
    result = transfer_ward(patients={'PAT001': {'ward': 'sample', 'admitted': True}}, patient_id='PAT001', new_ward='sample')
    assert type(result).__name__ == 'tuple'

def test_transfer_ward_02_empty_patients():
    result = transfer_ward(patients={}, patient_id='PAT001', new_ward='sample')
    assert type(result).__name__ == 'tuple'

def test_transfer_ward_03_none_input_patients():
    with pytest.raises(TypeError):
        transfer_ward(patients=None, patient_id='PAT001', new_ward='sample')

def test_transfer_ward_04_unmatched_key_patients():
    result = transfer_ward(patients={'__edge__': 1}, patient_id='PAT001', new_ward='sample')
    assert type(result).__name__ == 'tuple'

def test_transfer_ward_05_empty_string_patient_id():
    result = transfer_ward(patients={'PAT001': {'ward': 'sample', 'admitted': True}}, patient_id='', new_ward='sample')
    assert type(result).__name__ == 'tuple'

def test_transfer_ward_06_missing_value_patient_id():
    result = transfer_ward(patients={'PAT001': {'ward': 'sample', 'admitted': True}}, patient_id='__missing__', new_ward='sample')
    assert type(result).__name__ == 'tuple'

def test_transfer_ward_07_none_input_patient_id():
    result = transfer_ward(patients={'PAT001': {'ward': 'sample', 'admitted': True}}, patient_id=None, new_ward='sample')
    assert type(result).__name__ == 'tuple'

def test_transfer_ward_08_alternate_value_patient_id():
    result = transfer_ward(patients={'PAT001': {'ward': 'sample', 'admitted': True}}, patient_id='PAT001_edge', new_ward='sample')
    assert type(result).__name__ == 'tuple'

def test_transfer_ward_09_empty_string_new_ward():
    result = transfer_ward(patients={'PAT001': {'ward': 'sample', 'admitted': True}}, patient_id='PAT001', new_ward='')
    assert type(result).__name__ == 'tuple'

def test_transfer_ward_10_missing_value_new_ward():
    result = transfer_ward(patients={'PAT001': {'ward': 'sample', 'admitted': True}}, patient_id='PAT001', new_ward='__missing__')
    assert type(result).__name__ == 'tuple'
