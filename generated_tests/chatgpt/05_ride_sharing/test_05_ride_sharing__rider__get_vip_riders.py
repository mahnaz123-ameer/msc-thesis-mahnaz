from rider import get_vip_riders
import json
import pytest


def test_get_vip_riders_01_normal_example():
    result = get_vip_riders(riders={'RID001': {'active': True, 'total_rides': 10}})
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_vip_riders_02_empty_riders():
    result = get_vip_riders(riders={})
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_vip_riders_03_none_input_riders():
    with pytest.raises(AttributeError):
        get_vip_riders(riders=None)

def test_get_vip_riders_04_unmatched_key_riders():
    with pytest.raises(TypeError):
        get_vip_riders(riders={'__edge__': 1})

def test_get_vip_riders_additional_05_alternate_mapping_riders():
    with pytest.raises(TypeError):
        get_vip_riders(riders={'__case_0__': 0})

def test_get_vip_riders_additional_06_alternate_mapping_riders():
    with pytest.raises(TypeError):
        get_vip_riders(riders={'__case_1__': 1})

def test_get_vip_riders_additional_07_alternate_mapping_riders():
    with pytest.raises(TypeError):
        get_vip_riders(riders={'__case_2__': 2})

def test_get_vip_riders_additional_08_alternate_mapping_riders():
    with pytest.raises(TypeError):
        get_vip_riders(riders={'__case_3__': 3})

def test_get_vip_riders_additional_09_alternate_mapping_riders():
    with pytest.raises(TypeError):
        get_vip_riders(riders={'__case_4__': 4})

def test_get_vip_riders_additional_10_alternate_mapping_riders():
    with pytest.raises(TypeError):
        get_vip_riders(riders={'__case_5__': 5})
