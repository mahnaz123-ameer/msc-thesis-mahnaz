from ward import release_bed
import json
import pytest


def test_release_bed_01_normal_example():
    result = release_bed(wards={'WAR001': {'patients': [], 'occupied_beds': 10}}, ward_id='WAR001', patient_id='PAT001')
    assert type(result).__name__ == 'tuple'

def test_release_bed_02_empty_wards():
    result = release_bed(wards={}, ward_id='WAR001', patient_id='PAT001')
    assert type(result).__name__ == 'tuple'

def test_release_bed_03_none_input_wards():
    with pytest.raises(TypeError):
        release_bed(wards=None, ward_id='WAR001', patient_id='PAT001')

def test_release_bed_04_unmatched_key_wards():
    result = release_bed(wards={'__edge__': 1}, ward_id='WAR001', patient_id='PAT001')
    assert type(result).__name__ == 'tuple'

def test_release_bed_05_empty_string_ward_id():
    result = release_bed(wards={'WAR001': {'patients': [], 'occupied_beds': 10}}, ward_id='', patient_id='PAT001')
    assert type(result).__name__ == 'tuple'

def test_release_bed_06_missing_value_ward_id():
    result = release_bed(wards={'WAR001': {'patients': [], 'occupied_beds': 10}}, ward_id='__missing__', patient_id='PAT001')
    assert type(result).__name__ == 'tuple'

def test_release_bed_07_none_input_ward_id():
    result = release_bed(wards={'WAR001': {'patients': [], 'occupied_beds': 10}}, ward_id=None, patient_id='PAT001')
    assert type(result).__name__ == 'tuple'

def test_release_bed_08_alternate_value_ward_id():
    result = release_bed(wards={'WAR001': {'patients': [], 'occupied_beds': 10}}, ward_id='WAR001_edge', patient_id='PAT001')
    assert type(result).__name__ == 'tuple'

def test_release_bed_09_empty_string_patient_id():
    result = release_bed(wards={'WAR001': {'patients': [], 'occupied_beds': 10}}, ward_id='WAR001', patient_id='')
    assert type(result).__name__ == 'tuple'

def test_release_bed_10_missing_value_patient_id():
    result = release_bed(wards={'WAR001': {'patients': [], 'occupied_beds': 10}}, ward_id='WAR001', patient_id='__missing__')
    assert type(result).__name__ == 'tuple'
