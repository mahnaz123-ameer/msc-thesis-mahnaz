from promotions import redeem_loyalty_points
import json
import pytest


def test_redeem_loyalty_points_01_normal_example():
    result = redeem_loyalty_points(loyalty={'USE001': 10}, user_id='USE001', points=10)
    assert type(result).__name__ == 'tuple'

def test_redeem_loyalty_points_02_empty_loyalty():
    result = redeem_loyalty_points(loyalty={}, user_id='USE001', points=10)
    assert type(result).__name__ == 'tuple'

def test_redeem_loyalty_points_03_none_input_loyalty():
    with pytest.raises(TypeError):
        redeem_loyalty_points(loyalty=None, user_id='USE001', points=10)

def test_redeem_loyalty_points_04_unmatched_key_loyalty():
    result = redeem_loyalty_points(loyalty={'__edge__': 1}, user_id='USE001', points=10)
    assert type(result).__name__ == 'tuple'

def test_redeem_loyalty_points_05_empty_string_user_id():
    result = redeem_loyalty_points(loyalty={'USE001': 10}, user_id='', points=10)
    assert type(result).__name__ == 'tuple'

def test_redeem_loyalty_points_06_missing_value_user_id():
    result = redeem_loyalty_points(loyalty={'USE001': 10}, user_id='__missing__', points=10)
    assert type(result).__name__ == 'tuple'

def test_redeem_loyalty_points_07_none_input_user_id():
    result = redeem_loyalty_points(loyalty={'USE001': 10}, user_id=None, points=10)
    assert type(result).__name__ == 'tuple'

def test_redeem_loyalty_points_08_alternate_value_user_id():
    result = redeem_loyalty_points(loyalty={'USE001': 10}, user_id='USE001_edge', points=10)
    assert type(result).__name__ == 'tuple'

def test_redeem_loyalty_points_09_zero_points():
    result = redeem_loyalty_points(loyalty={'USE001': 10}, user_id='USE001', points=0)
    assert type(result).__name__ == 'tuple'

def test_redeem_loyalty_points_10_one_points():
    result = redeem_loyalty_points(loyalty={'USE001': 10}, user_id='USE001', points=1)
    assert type(result).__name__ == 'tuple'
