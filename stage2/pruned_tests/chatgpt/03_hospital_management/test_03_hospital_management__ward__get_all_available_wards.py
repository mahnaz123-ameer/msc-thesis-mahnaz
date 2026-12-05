from ward import get_all_available_wards
import json
import pytest


def test_get_all_available_wards_01_normal_example():
    result = get_all_available_wards(wards={'WAR001': {'active': True, 'occupied_beds': 10, 'total_beds': 10}})
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_all_available_wards_02_empty_wards():
    result = get_all_available_wards(wards={})
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_all_available_wards_03_none_input_wards():
    with pytest.raises(AttributeError):
        get_all_available_wards(wards=None)

def test_get_all_available_wards_04_unmatched_key_wards():
    with pytest.raises(TypeError):
        get_all_available_wards(wards={'__edge__': 1})

def test_get_all_available_wards_additional_05_alternate_mapping_wards():
    with pytest.raises(TypeError):
        get_all_available_wards(wards={'__case_0__': 0})

def test_get_all_available_wards_additional_06_alternate_mapping_wards():
    with pytest.raises(TypeError):
        get_all_available_wards(wards={'__case_1__': 1})

def test_get_all_available_wards_additional_07_alternate_mapping_wards():
    with pytest.raises(TypeError):
        get_all_available_wards(wards={'__case_2__': 2})

def test_get_all_available_wards_additional_08_alternate_mapping_wards():
    with pytest.raises(TypeError):
        get_all_available_wards(wards={'__case_3__': 3})

def test_get_all_available_wards_additional_09_alternate_mapping_wards():
    with pytest.raises(TypeError):
        get_all_available_wards(wards={'__case_4__': 4})

def test_get_all_available_wards_additional_10_alternate_mapping_wards():
    with pytest.raises(TypeError):
        get_all_available_wards(wards={'__case_5__': 5})
