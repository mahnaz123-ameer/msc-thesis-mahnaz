from driver import get_average_rating
import json
import pytest


def test_get_average_rating_01_normal_example():
    result = get_average_rating(drivers={'DRI001': {'rating': [10, 20, 10]}}, driver_id='DRI001')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '13.33'

def test_get_average_rating_02_empty_drivers():
    result = get_average_rating(drivers={}, driver_id='DRI001')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_average_rating_03_none_input_drivers():
    with pytest.raises(TypeError):
        get_average_rating(drivers=None, driver_id='DRI001')

def test_get_average_rating_04_unmatched_key_drivers():
    result = get_average_rating(drivers={'__edge__': 1}, driver_id='DRI001')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'



def test_get_average_rating_07_none_input_driver_id():
    result = get_average_rating(drivers={'DRI001': {'rating': [10, 20, 10]}}, driver_id=None)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'



def test_get_average_rating_10_combined_boundary_inputs():
    with pytest.raises(TypeError):
        get_average_rating(drivers=None, driver_id='DRI001_edge')
