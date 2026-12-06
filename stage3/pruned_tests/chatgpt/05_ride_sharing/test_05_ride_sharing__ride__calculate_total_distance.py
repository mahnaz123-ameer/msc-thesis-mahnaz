from ride import calculate_total_distance
import json
import pytest


def test_calculate_total_distance_01_normal_example():
    result = calculate_total_distance(rides={'RID001': {'distance_km': 12.5, 'driver_id': 'DRI001', 'status': 'active'}}, driver_id='DRI001')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_total_distance_02_empty_rides():
    result = calculate_total_distance(rides={}, driver_id='DRI001')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_total_distance_03_none_input_rides():
    with pytest.raises(AttributeError):
        calculate_total_distance(rides=None, driver_id='DRI001')

def test_calculate_total_distance_04_unmatched_key_rides():
    with pytest.raises(TypeError):
        calculate_total_distance(rides={'__edge__': 1}, driver_id='DRI001')



def test_calculate_total_distance_07_none_input_driver_id():
    result = calculate_total_distance(rides={'RID001': {'distance_km': 12.5, 'driver_id': 'DRI001', 'status': 'active'}}, driver_id=None)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'



