from rider import get_rider_level
import json
import pytest


def test_get_rider_level_01_normal_example():
    result = get_rider_level(riders={'RID001': {'total_rides': 150}}, rider_id='RID001')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"VIP"'

def test_get_rider_level_02_empty_riders():
    result = get_rider_level(riders={}, rider_id='RID001')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_rider_level_03_none_input_riders():
    with pytest.raises(TypeError):
        get_rider_level(riders=None, rider_id='RID001')

def test_get_rider_level_04_unmatched_key_riders():
    result = get_rider_level(riders={'__edge__': 1}, rider_id='RID001')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_rider_level_05_empty_string_rider_id():
    result = get_rider_level(riders={'RID001': {'total_rides': 150}}, rider_id='')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_rider_level_06_missing_value_rider_id():
    result = get_rider_level(riders={'RID001': {'total_rides': 150}}, rider_id='__missing__')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_rider_level_07_none_input_rider_id():
    result = get_rider_level(riders={'RID001': {'total_rides': 150}}, rider_id=None)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_rider_level_08_alternate_value_rider_id():
    result = get_rider_level(riders={'RID001': {'total_rides': 150}}, rider_id='RID001_edge')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_rider_level_09_combined_boundary_inputs():
    result = get_rider_level(riders={}, rider_id='__missing__')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_rider_level_10_combined_boundary_inputs():
    with pytest.raises(TypeError):
        get_rider_level(riders=None, rider_id='RID001_edge')
