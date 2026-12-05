from driver import add_earning
import json
import pytest


def test_add_earning_01_normal_example():
    result = add_earning(drivers={'DRI001': {'total_earnings': 10, 'balance': 5000, 'total_rides': 10}}, driver_id='DRI001', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_add_earning_02_empty_drivers():
    result = add_earning(drivers={}, driver_id='DRI001', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_add_earning_03_none_input_drivers():
    with pytest.raises(TypeError):
        add_earning(drivers=None, driver_id='DRI001', amount=1000)

def test_add_earning_04_unmatched_key_drivers():
    result = add_earning(drivers={'__edge__': 1}, driver_id='DRI001', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_add_earning_05_empty_string_driver_id():
    result = add_earning(drivers={'DRI001': {'total_earnings': 10, 'balance': 5000, 'total_rides': 10}}, driver_id='', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_add_earning_06_missing_value_driver_id():
    result = add_earning(drivers={'DRI001': {'total_earnings': 10, 'balance': 5000, 'total_rides': 10}}, driver_id='__missing__', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_add_earning_07_none_input_driver_id():
    result = add_earning(drivers={'DRI001': {'total_earnings': 10, 'balance': 5000, 'total_rides': 10}}, driver_id=None, amount=1000)
    assert type(result).__name__ == 'tuple'

def test_add_earning_08_alternate_value_driver_id():
    result = add_earning(drivers={'DRI001': {'total_earnings': 10, 'balance': 5000, 'total_rides': 10}}, driver_id='DRI001_edge', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_add_earning_09_zero_amount():
    result = add_earning(drivers={'DRI001': {'total_earnings': 10, 'balance': 5000, 'total_rides': 10}}, driver_id='DRI001', amount=0)
    assert type(result).__name__ == 'tuple'

def test_add_earning_10_one_amount():
    result = add_earning(drivers={'DRI001': {'total_earnings': 10, 'balance': 5000, 'total_rides': 10}}, driver_id='DRI001', amount=1)
    assert type(result).__name__ == 'tuple'
