from ward import deactivate_ward
import json
import pytest


def test_deactivate_ward_01_normal_example():
    result = deactivate_ward(wards={'WAR001': {'active': 'sample', 'occupied_beds': 0}}, ward_id='WAR001')
    assert type(result).__name__ == 'tuple'

def test_deactivate_ward_02_empty_wards():
    result = deactivate_ward(wards={}, ward_id='WAR001')
    assert type(result).__name__ == 'tuple'

def test_deactivate_ward_03_none_input_wards():
    with pytest.raises(TypeError):
        deactivate_ward(wards=None, ward_id='WAR001')

def test_deactivate_ward_04_unmatched_key_wards():
    result = deactivate_ward(wards={'__edge__': 1}, ward_id='WAR001')
    assert type(result).__name__ == 'tuple'

def test_deactivate_ward_05_empty_string_ward_id():
    result = deactivate_ward(wards={'WAR001': {'active': 'sample', 'occupied_beds': 0}}, ward_id='')
    assert type(result).__name__ == 'tuple'

def test_deactivate_ward_06_missing_value_ward_id():
    result = deactivate_ward(wards={'WAR001': {'active': 'sample', 'occupied_beds': 0}}, ward_id='__missing__')
    assert type(result).__name__ == 'tuple'

def test_deactivate_ward_07_none_input_ward_id():
    result = deactivate_ward(wards={'WAR001': {'active': 'sample', 'occupied_beds': 0}}, ward_id=None)
    assert type(result).__name__ == 'tuple'

def test_deactivate_ward_08_alternate_value_ward_id():
    result = deactivate_ward(wards={'WAR001': {'active': 'sample', 'occupied_beds': 0}}, ward_id='WAR001_edge')
    assert type(result).__name__ == 'tuple'

def test_deactivate_ward_09_combined_boundary_inputs():
    result = deactivate_ward(wards={}, ward_id='__missing__')
    assert type(result).__name__ == 'tuple'

def test_deactivate_ward_10_combined_boundary_inputs():
    with pytest.raises(TypeError):
        deactivate_ward(wards=None, ward_id='WAR001_edge')
