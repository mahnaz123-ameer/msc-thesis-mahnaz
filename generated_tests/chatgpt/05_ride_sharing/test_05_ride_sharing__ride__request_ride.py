from ride import request_ride
import json
import pytest


def test_request_ride_01_normal_example():
    result = request_ride(rides={}, ride_id='RID001', rider_id='RID001', pickup='Gulshan', dropoff='Dhanmondi')
    assert type(result).__name__ == 'tuple'

def test_request_ride_02_none_input_rides():
    with pytest.raises(TypeError):
        request_ride(rides=None, ride_id='RID001', rider_id='RID001', pickup='Gulshan', dropoff='Dhanmondi')

def test_request_ride_03_unmatched_key_rides():
    result = request_ride(rides={'__edge__': 1}, ride_id='RID001', rider_id='RID001', pickup='Gulshan', dropoff='Dhanmondi')
    assert type(result).__name__ == 'tuple'

def test_request_ride_04_empty_string_ride_id():
    result = request_ride(rides={}, ride_id='', rider_id='RID001', pickup='Gulshan', dropoff='Dhanmondi')
    assert type(result).__name__ == 'tuple'

def test_request_ride_05_missing_value_ride_id():
    result = request_ride(rides={}, ride_id='__missing__', rider_id='RID001', pickup='Gulshan', dropoff='Dhanmondi')
    assert type(result).__name__ == 'tuple'

def test_request_ride_06_none_input_ride_id():
    result = request_ride(rides={}, ride_id=None, rider_id='RID001', pickup='Gulshan', dropoff='Dhanmondi')
    assert type(result).__name__ == 'tuple'

def test_request_ride_07_alternate_value_ride_id():
    result = request_ride(rides={}, ride_id='RID001_edge', rider_id='RID001', pickup='Gulshan', dropoff='Dhanmondi')
    assert type(result).__name__ == 'tuple'

def test_request_ride_08_empty_string_rider_id():
    result = request_ride(rides={}, ride_id='RID001', rider_id='', pickup='Gulshan', dropoff='Dhanmondi')
    assert type(result).__name__ == 'tuple'

def test_request_ride_09_missing_value_rider_id():
    result = request_ride(rides={}, ride_id='RID001', rider_id='__missing__', pickup='Gulshan', dropoff='Dhanmondi')
    assert type(result).__name__ == 'tuple'

def test_request_ride_10_none_input_rider_id():
    result = request_ride(rides={}, ride_id='RID001', rider_id=None, pickup='Gulshan', dropoff='Dhanmondi')
    assert type(result).__name__ == 'tuple'
