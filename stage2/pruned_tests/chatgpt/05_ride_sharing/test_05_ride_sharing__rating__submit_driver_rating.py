from rating import submit_driver_rating
import json
import pytest


def test_submit_driver_rating_01_normal_example():
    result = submit_driver_rating(ratings={}, ride_id='RID001', rider_id='RID001', driver_id='DRI001', score=5)
    assert type(result).__name__ == 'tuple'

def test_submit_driver_rating_02_none_input_ratings():
    with pytest.raises(TypeError):
        submit_driver_rating(ratings=None, ride_id='RID001', rider_id='RID001', driver_id='DRI001', score=5)

def test_submit_driver_rating_03_unmatched_key_ratings():
    result = submit_driver_rating(ratings={'__edge__': 1}, ride_id='RID001', rider_id='RID001', driver_id='DRI001', score=5)
    assert type(result).__name__ == 'tuple'

def test_submit_driver_rating_04_empty_string_ride_id():
    result = submit_driver_rating(ratings={}, ride_id='', rider_id='RID001', driver_id='DRI001', score=5)
    assert type(result).__name__ == 'tuple'

def test_submit_driver_rating_05_missing_value_ride_id():
    result = submit_driver_rating(ratings={}, ride_id='__missing__', rider_id='RID001', driver_id='DRI001', score=5)
    assert type(result).__name__ == 'tuple'

def test_submit_driver_rating_06_none_input_ride_id():
    result = submit_driver_rating(ratings={}, ride_id=None, rider_id='RID001', driver_id='DRI001', score=5)
    assert type(result).__name__ == 'tuple'

def test_submit_driver_rating_07_alternate_value_ride_id():
    result = submit_driver_rating(ratings={}, ride_id='RID001_edge', rider_id='RID001', driver_id='DRI001', score=5)
    assert type(result).__name__ == 'tuple'

def test_submit_driver_rating_08_empty_string_rider_id():
    result = submit_driver_rating(ratings={}, ride_id='RID001', rider_id='', driver_id='DRI001', score=5)
    assert type(result).__name__ == 'tuple'

def test_submit_driver_rating_09_missing_value_rider_id():
    result = submit_driver_rating(ratings={}, ride_id='RID001', rider_id='__missing__', driver_id='DRI001', score=5)
    assert type(result).__name__ == 'tuple'

def test_submit_driver_rating_10_none_input_rider_id():
    result = submit_driver_rating(ratings={}, ride_id='RID001', rider_id=None, driver_id='DRI001', score=5)
    assert type(result).__name__ == 'tuple'
