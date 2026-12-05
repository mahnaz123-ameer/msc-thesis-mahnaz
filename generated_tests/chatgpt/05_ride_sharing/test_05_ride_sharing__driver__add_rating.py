from driver import add_rating
import json
import pytest


def test_add_rating_01_normal_example():
    result = add_rating(drivers={'DRI001': {'rating': []}}, driver_id='DRI001', rating=4.5)
    assert type(result).__name__ == 'tuple'

def test_add_rating_02_empty_drivers():
    result = add_rating(drivers={}, driver_id='DRI001', rating=4.5)
    assert type(result).__name__ == 'tuple'

def test_add_rating_03_none_input_drivers():
    with pytest.raises(TypeError):
        add_rating(drivers=None, driver_id='DRI001', rating=4.5)

def test_add_rating_04_unmatched_key_drivers():
    result = add_rating(drivers={'__edge__': 1}, driver_id='DRI001', rating=4.5)
    assert type(result).__name__ == 'tuple'

def test_add_rating_05_empty_string_driver_id():
    result = add_rating(drivers={'DRI001': {'rating': []}}, driver_id='', rating=4.5)
    assert type(result).__name__ == 'tuple'

def test_add_rating_06_missing_value_driver_id():
    result = add_rating(drivers={'DRI001': {'rating': []}}, driver_id='__missing__', rating=4.5)
    assert type(result).__name__ == 'tuple'

def test_add_rating_07_none_input_driver_id():
    result = add_rating(drivers={'DRI001': {'rating': []}}, driver_id=None, rating=4.5)
    assert type(result).__name__ == 'tuple'

def test_add_rating_08_alternate_value_driver_id():
    result = add_rating(drivers={'DRI001': {'rating': []}}, driver_id='DRI001_edge', rating=4.5)
    assert type(result).__name__ == 'tuple'

def test_add_rating_09_zero_rating():
    result = add_rating(drivers={'DRI001': {'rating': []}}, driver_id='DRI001', rating=0)
    assert type(result).__name__ == 'tuple'

def test_add_rating_10_one_rating():
    result = add_rating(drivers={'DRI001': {'rating': []}}, driver_id='DRI001', rating=1)
    assert type(result).__name__ == 'tuple'
