from driver import withdraw_earnings
import json
import pytest


def test_withdraw_earnings_01_normal_example():
    result = withdraw_earnings(drivers={'DRI001': {'balance': 5000}}, driver_id='DRI001', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_withdraw_earnings_02_empty_drivers():
    result = withdraw_earnings(drivers={}, driver_id='DRI001', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_withdraw_earnings_03_none_input_drivers():
    with pytest.raises(TypeError):
        withdraw_earnings(drivers=None, driver_id='DRI001', amount=1000)

def test_withdraw_earnings_04_unmatched_key_drivers():
    result = withdraw_earnings(drivers={'__edge__': 1}, driver_id='DRI001', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_withdraw_earnings_05_empty_string_driver_id():
    result = withdraw_earnings(drivers={'DRI001': {'balance': 5000}}, driver_id='', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_withdraw_earnings_06_missing_value_driver_id():
    result = withdraw_earnings(drivers={'DRI001': {'balance': 5000}}, driver_id='__missing__', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_withdraw_earnings_07_none_input_driver_id():
    result = withdraw_earnings(drivers={'DRI001': {'balance': 5000}}, driver_id=None, amount=1000)
    assert type(result).__name__ == 'tuple'

def test_withdraw_earnings_08_alternate_value_driver_id():
    result = withdraw_earnings(drivers={'DRI001': {'balance': 5000}}, driver_id='DRI001_edge', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_withdraw_earnings_09_zero_amount():
    result = withdraw_earnings(drivers={'DRI001': {'balance': 5000}}, driver_id='DRI001', amount=0)
    assert type(result).__name__ == 'tuple'

def test_withdraw_earnings_10_one_amount():
    result = withdraw_earnings(drivers={'DRI001': {'balance': 5000}}, driver_id='DRI001', amount=1)
    assert type(result).__name__ == 'tuple'
