from safety import share_trip
import json
import pytest


def test_share_trip_01_normal_example():
    result = share_trip(trips_shared={}, ride_id='RID001', rider_id='RID001', contact_phone=True)
    assert type(result).__name__ == 'tuple'

def test_share_trip_02_none_input_trips_shared():
    result = share_trip(trips_shared=None, ride_id='RID001', rider_id='RID001', contact_phone=True)
    assert type(result).__name__ == 'tuple'

def test_share_trip_03_unmatched_key_trips_shared():
    result = share_trip(trips_shared={'__edge__': 1}, ride_id='RID001', rider_id='RID001', contact_phone=True)
    assert type(result).__name__ == 'tuple'

def test_share_trip_04_empty_string_ride_id():
    result = share_trip(trips_shared={}, ride_id='', rider_id='RID001', contact_phone=True)
    assert type(result).__name__ == 'tuple'


def test_share_trip_06_none_input_ride_id():
    result = share_trip(trips_shared={}, ride_id=None, rider_id='RID001', contact_phone=True)
    assert type(result).__name__ == 'tuple'




def test_share_trip_10_none_input_rider_id():
    result = share_trip(trips_shared={}, ride_id='RID001', rider_id=None, contact_phone=True)
    assert type(result).__name__ == 'tuple'
