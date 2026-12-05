from ride import get_rider_rides
import json
import pytest


def test_get_rider_rides_01_normal_example():
    result = get_rider_rides(rides={'RID001': {'rider_id': 'RID001'}}, rider_id='RID001')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"RID001": {"rider_id": "RID001"}}'

def test_get_rider_rides_02_empty_rides():
    result = get_rider_rides(rides={}, rider_id='RID001')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_rider_rides_03_none_input_rides():
    with pytest.raises(AttributeError):
        get_rider_rides(rides=None, rider_id='RID001')

def test_get_rider_rides_04_unmatched_key_rides():
    with pytest.raises(TypeError):
        get_rider_rides(rides={'__edge__': 1}, rider_id='RID001')

def test_get_rider_rides_05_empty_string_rider_id():
    result = get_rider_rides(rides={'RID001': {'rider_id': 'RID001'}}, rider_id='')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_rider_rides_06_missing_value_rider_id():
    result = get_rider_rides(rides={'RID001': {'rider_id': 'RID001'}}, rider_id='__missing__')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_rider_rides_07_none_input_rider_id():
    result = get_rider_rides(rides={'RID001': {'rider_id': 'RID001'}}, rider_id=None)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_rider_rides_08_alternate_value_rider_id():
    result = get_rider_rides(rides={'RID001': {'rider_id': 'RID001'}}, rider_id='RID001_edge')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_rider_rides_09_combined_boundary_inputs():
    result = get_rider_rides(rides={}, rider_id='__missing__')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_rider_rides_10_combined_boundary_inputs():
    with pytest.raises(AttributeError):
        get_rider_rides(rides=None, rider_id='RID001_edge')
