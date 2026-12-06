from ride import count_completed_rides
import json
import pytest


def test_count_completed_rides_01_normal_example():
    result = count_completed_rides(rides={'RID001': {'driver_id': 'DRI001', 'status': 'active'}}, driver_id='DRI001')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_count_completed_rides_02_empty_rides():
    result = count_completed_rides(rides={}, driver_id='DRI001')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_count_completed_rides_03_none_input_rides():
    with pytest.raises(AttributeError):
        count_completed_rides(rides=None, driver_id='DRI001')

def test_count_completed_rides_04_unmatched_key_rides():
    with pytest.raises(TypeError):
        count_completed_rides(rides={'__edge__': 1}, driver_id='DRI001')



def test_count_completed_rides_07_none_input_driver_id():
    result = count_completed_rides(rides={'RID001': {'driver_id': 'DRI001', 'status': 'active'}}, driver_id=None)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'



