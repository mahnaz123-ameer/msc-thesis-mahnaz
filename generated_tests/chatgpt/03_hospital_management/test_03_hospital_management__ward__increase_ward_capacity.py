from ward import increase_ward_capacity
import json
import pytest


def test_increase_ward_capacity_01_normal_example():
    result = increase_ward_capacity(wards={'WAR001': {'total_beds': 10}}, ward_id='WAR001', additional_beds=10)
    assert type(result).__name__ == 'tuple'

def test_increase_ward_capacity_02_empty_wards():
    result = increase_ward_capacity(wards={}, ward_id='WAR001', additional_beds=10)
    assert type(result).__name__ == 'tuple'

def test_increase_ward_capacity_03_none_input_wards():
    with pytest.raises(TypeError):
        increase_ward_capacity(wards=None, ward_id='WAR001', additional_beds=10)

def test_increase_ward_capacity_04_unmatched_key_wards():
    result = increase_ward_capacity(wards={'__edge__': 1}, ward_id='WAR001', additional_beds=10)
    assert type(result).__name__ == 'tuple'

def test_increase_ward_capacity_05_empty_string_ward_id():
    result = increase_ward_capacity(wards={'WAR001': {'total_beds': 10}}, ward_id='', additional_beds=10)
    assert type(result).__name__ == 'tuple'

def test_increase_ward_capacity_06_missing_value_ward_id():
    result = increase_ward_capacity(wards={'WAR001': {'total_beds': 10}}, ward_id='__missing__', additional_beds=10)
    assert type(result).__name__ == 'tuple'

def test_increase_ward_capacity_07_none_input_ward_id():
    result = increase_ward_capacity(wards={'WAR001': {'total_beds': 10}}, ward_id=None, additional_beds=10)
    assert type(result).__name__ == 'tuple'

def test_increase_ward_capacity_08_alternate_value_ward_id():
    result = increase_ward_capacity(wards={'WAR001': {'total_beds': 10}}, ward_id='WAR001_edge', additional_beds=10)
    assert type(result).__name__ == 'tuple'

def test_increase_ward_capacity_09_zero_additional_beds():
    result = increase_ward_capacity(wards={'WAR001': {'total_beds': 10}}, ward_id='WAR001', additional_beds=0)
    assert type(result).__name__ == 'tuple'

def test_increase_ward_capacity_10_one_additional_beds():
    result = increase_ward_capacity(wards={'WAR001': {'total_beds': 10}}, ward_id='WAR001', additional_beds=1)
    assert type(result).__name__ == 'tuple'
