from ride import get_cancellation_rate
import json
import pytest


def test_get_cancellation_rate_01_normal_example():
    result = get_cancellation_rate(rides={'RID001': {'driver_id': 'DRI001', 'status': 'active'}}, driver_id='DRI001')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_get_cancellation_rate_02_empty_rides():
    result = get_cancellation_rate(rides={}, driver_id='DRI001')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_get_cancellation_rate_03_none_input_rides():
    with pytest.raises(AttributeError):
        get_cancellation_rate(rides=None, driver_id='DRI001')

def test_get_cancellation_rate_04_unmatched_key_rides():
    with pytest.raises(TypeError):
        get_cancellation_rate(rides={'__edge__': 1}, driver_id='DRI001')

def test_get_cancellation_rate_05_empty_string_driver_id():
    result = get_cancellation_rate(rides={'RID001': {'driver_id': 'DRI001', 'status': 'active'}}, driver_id='')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_get_cancellation_rate_06_missing_value_driver_id():
    result = get_cancellation_rate(rides={'RID001': {'driver_id': 'DRI001', 'status': 'active'}}, driver_id='__missing__')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_get_cancellation_rate_07_none_input_driver_id():
    result = get_cancellation_rate(rides={'RID001': {'driver_id': 'DRI001', 'status': 'active'}}, driver_id=None)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_get_cancellation_rate_08_alternate_value_driver_id():
    result = get_cancellation_rate(rides={'RID001': {'driver_id': 'DRI001', 'status': 'active'}}, driver_id='DRI001_edge')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_get_cancellation_rate_09_combined_boundary_inputs():
    result = get_cancellation_rate(rides={}, driver_id='__missing__')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_get_cancellation_rate_10_combined_boundary_inputs():
    with pytest.raises(AttributeError):
        get_cancellation_rate(rides=None, driver_id='DRI001_edge')
