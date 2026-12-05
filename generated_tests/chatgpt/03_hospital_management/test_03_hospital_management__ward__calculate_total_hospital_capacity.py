from ward import calculate_total_hospital_capacity
import json
import pytest


def test_calculate_total_hospital_capacity_01_normal_example():
    result = calculate_total_hospital_capacity(wards={'WAR001': {'total_beds': 10, 'active': True}})
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '10'

def test_calculate_total_hospital_capacity_02_empty_wards():
    result = calculate_total_hospital_capacity(wards={})
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_total_hospital_capacity_03_none_input_wards():
    with pytest.raises(AttributeError):
        calculate_total_hospital_capacity(wards=None)

def test_calculate_total_hospital_capacity_04_unmatched_key_wards():
    with pytest.raises(TypeError):
        calculate_total_hospital_capacity(wards={'__edge__': 1})

def test_calculate_total_hospital_capacity_additional_05_alternate_mapping_wards():
    with pytest.raises(TypeError):
        calculate_total_hospital_capacity(wards={'__case_0__': 0})

def test_calculate_total_hospital_capacity_additional_06_alternate_mapping_wards():
    with pytest.raises(TypeError):
        calculate_total_hospital_capacity(wards={'__case_1__': 1})

def test_calculate_total_hospital_capacity_additional_07_alternate_mapping_wards():
    with pytest.raises(TypeError):
        calculate_total_hospital_capacity(wards={'__case_2__': 2})

def test_calculate_total_hospital_capacity_additional_08_alternate_mapping_wards():
    with pytest.raises(TypeError):
        calculate_total_hospital_capacity(wards={'__case_3__': 3})

def test_calculate_total_hospital_capacity_additional_09_alternate_mapping_wards():
    with pytest.raises(TypeError):
        calculate_total_hospital_capacity(wards={'__case_4__': 4})

def test_calculate_total_hospital_capacity_additional_10_alternate_mapping_wards():
    with pytest.raises(TypeError):
        calculate_total_hospital_capacity(wards={'__case_5__': 5})
