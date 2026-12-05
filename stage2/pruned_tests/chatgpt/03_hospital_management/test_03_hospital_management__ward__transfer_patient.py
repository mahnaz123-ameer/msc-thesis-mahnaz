from ward import transfer_patient
import json
import pytest


def test_transfer_patient_01_normal_example():
    result = transfer_patient(wards={'TW001': {'patients': [], 'occupied_beds': 10, 'active': True, 'total_beds': 10}}, from_ward_id='FW001', to_ward_id='TW001', patient_id='PAT001')
    assert type(result).__name__ == 'tuple'

def test_transfer_patient_02_empty_wards():
    result = transfer_patient(wards={}, from_ward_id='FW001', to_ward_id='TW001', patient_id='PAT001')
    assert type(result).__name__ == 'tuple'

def test_transfer_patient_03_none_input_wards():
    with pytest.raises(TypeError):
        transfer_patient(wards=None, from_ward_id='FW001', to_ward_id='TW001', patient_id='PAT001')

def test_transfer_patient_04_unmatched_key_wards():
    result = transfer_patient(wards={'__edge__': 1}, from_ward_id='FW001', to_ward_id='TW001', patient_id='PAT001')
    assert type(result).__name__ == 'tuple'

def test_transfer_patient_05_empty_string_from_ward_id():
    result = transfer_patient(wards={'TW001': {'patients': [], 'occupied_beds': 10, 'active': True, 'total_beds': 10}}, from_ward_id='', to_ward_id='TW001', patient_id='PAT001')
    assert type(result).__name__ == 'tuple'

def test_transfer_patient_06_missing_value_from_ward_id():
    result = transfer_patient(wards={'TW001': {'patients': [], 'occupied_beds': 10, 'active': True, 'total_beds': 10}}, from_ward_id='__missing__', to_ward_id='TW001', patient_id='PAT001')
    assert type(result).__name__ == 'tuple'

def test_transfer_patient_07_none_input_from_ward_id():
    result = transfer_patient(wards={'TW001': {'patients': [], 'occupied_beds': 10, 'active': True, 'total_beds': 10}}, from_ward_id=None, to_ward_id='TW001', patient_id='PAT001')
    assert type(result).__name__ == 'tuple'

def test_transfer_patient_08_alternate_value_from_ward_id():
    result = transfer_patient(wards={'TW001': {'patients': [], 'occupied_beds': 10, 'active': True, 'total_beds': 10}}, from_ward_id='FW001_edge', to_ward_id='TW001', patient_id='PAT001')
    assert type(result).__name__ == 'tuple'

def test_transfer_patient_09_empty_string_to_ward_id():
    result = transfer_patient(wards={'TW001': {'patients': [], 'occupied_beds': 10, 'active': True, 'total_beds': 10}}, from_ward_id='FW001', to_ward_id='', patient_id='PAT001')
    assert type(result).__name__ == 'tuple'

def test_transfer_patient_10_missing_value_to_ward_id():
    result = transfer_patient(wards={'TW001': {'patients': [], 'occupied_beds': 10, 'active': True, 'total_beds': 10}}, from_ward_id='FW001', to_ward_id='__missing__', patient_id='PAT001')
    assert type(result).__name__ == 'tuple'
