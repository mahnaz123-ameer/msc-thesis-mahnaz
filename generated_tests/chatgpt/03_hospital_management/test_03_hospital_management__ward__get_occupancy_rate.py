from ward import get_occupancy_rate
import json
import pytest


def test_get_occupancy_rate_01_normal_example():
    result = get_occupancy_rate(wards={'WAR001': {'total_beds': 10, 'occupied_beds': 10}}, ward_id='WAR001')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '100.0'

def test_get_occupancy_rate_02_empty_wards():
    result = get_occupancy_rate(wards={}, ward_id='WAR001')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_occupancy_rate_03_none_input_wards():
    with pytest.raises(TypeError):
        get_occupancy_rate(wards=None, ward_id='WAR001')

def test_get_occupancy_rate_04_unmatched_key_wards():
    result = get_occupancy_rate(wards={'__edge__': 1}, ward_id='WAR001')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_occupancy_rate_05_empty_string_ward_id():
    result = get_occupancy_rate(wards={'WAR001': {'total_beds': 10, 'occupied_beds': 10}}, ward_id='')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_occupancy_rate_06_missing_value_ward_id():
    result = get_occupancy_rate(wards={'WAR001': {'total_beds': 10, 'occupied_beds': 10}}, ward_id='__missing__')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_occupancy_rate_07_none_input_ward_id():
    result = get_occupancy_rate(wards={'WAR001': {'total_beds': 10, 'occupied_beds': 10}}, ward_id=None)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_occupancy_rate_08_alternate_value_ward_id():
    result = get_occupancy_rate(wards={'WAR001': {'total_beds': 10, 'occupied_beds': 10}}, ward_id='WAR001_edge')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_occupancy_rate_09_combined_boundary_inputs():
    result = get_occupancy_rate(wards={}, ward_id='__missing__')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_occupancy_rate_10_combined_boundary_inputs():
    with pytest.raises(TypeError):
        get_occupancy_rate(wards=None, ward_id='WAR001_edge')
