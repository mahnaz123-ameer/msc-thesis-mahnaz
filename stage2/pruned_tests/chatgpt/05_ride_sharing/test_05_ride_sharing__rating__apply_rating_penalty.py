from rating import apply_rating_penalty
import json
import pytest


def test_apply_rating_penalty_01_normal_example():
    result = apply_rating_penalty(drivers={'DRI001': {'penalty_points': 10}}, driver_id='DRI001', penalty_points=10)
    assert type(result).__name__ == 'tuple'

def test_apply_rating_penalty_02_empty_drivers():
    result = apply_rating_penalty(drivers={}, driver_id='DRI001', penalty_points=10)
    assert type(result).__name__ == 'tuple'

def test_apply_rating_penalty_03_none_input_drivers():
    with pytest.raises(TypeError):
        apply_rating_penalty(drivers=None, driver_id='DRI001', penalty_points=10)

def test_apply_rating_penalty_04_unmatched_key_drivers():
    result = apply_rating_penalty(drivers={'__edge__': 1}, driver_id='DRI001', penalty_points=10)
    assert type(result).__name__ == 'tuple'

def test_apply_rating_penalty_05_empty_string_driver_id():
    result = apply_rating_penalty(drivers={'DRI001': {'penalty_points': 10}}, driver_id='', penalty_points=10)
    assert type(result).__name__ == 'tuple'

def test_apply_rating_penalty_06_missing_value_driver_id():
    result = apply_rating_penalty(drivers={'DRI001': {'penalty_points': 10}}, driver_id='__missing__', penalty_points=10)
    assert type(result).__name__ == 'tuple'

def test_apply_rating_penalty_07_none_input_driver_id():
    result = apply_rating_penalty(drivers={'DRI001': {'penalty_points': 10}}, driver_id=None, penalty_points=10)
    assert type(result).__name__ == 'tuple'

def test_apply_rating_penalty_08_alternate_value_driver_id():
    result = apply_rating_penalty(drivers={'DRI001': {'penalty_points': 10}}, driver_id='DRI001_edge', penalty_points=10)
    assert type(result).__name__ == 'tuple'

def test_apply_rating_penalty_09_zero_penalty_points():
    result = apply_rating_penalty(drivers={'DRI001': {'penalty_points': 10}}, driver_id='DRI001', penalty_points=0)
    assert type(result).__name__ == 'tuple'

def test_apply_rating_penalty_10_one_penalty_points():
    result = apply_rating_penalty(drivers={'DRI001': {'penalty_points': 10}}, driver_id='DRI001', penalty_points=1)
    assert type(result).__name__ == 'tuple'
