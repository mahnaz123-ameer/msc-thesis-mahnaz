from rider import redeem_loyalty_points
import json
import pytest


def test_redeem_loyalty_points_01_normal_example():
    result = redeem_loyalty_points(riders={'RID001': {'loyalty_points': 10, 'wallet_balance': 5000}}, rider_id='RID001', points=10)
    assert type(result).__name__ == 'tuple'

def test_redeem_loyalty_points_02_empty_riders():
    result = redeem_loyalty_points(riders={}, rider_id='RID001', points=10)
    assert type(result).__name__ == 'tuple'

def test_redeem_loyalty_points_03_none_input_riders():
    with pytest.raises(TypeError):
        redeem_loyalty_points(riders=None, rider_id='RID001', points=10)

def test_redeem_loyalty_points_04_unmatched_key_riders():
    result = redeem_loyalty_points(riders={'__edge__': 1}, rider_id='RID001', points=10)
    assert type(result).__name__ == 'tuple'

def test_redeem_loyalty_points_05_empty_string_rider_id():
    result = redeem_loyalty_points(riders={'RID001': {'loyalty_points': 10, 'wallet_balance': 5000}}, rider_id='', points=10)
    assert type(result).__name__ == 'tuple'

def test_redeem_loyalty_points_06_missing_value_rider_id():
    result = redeem_loyalty_points(riders={'RID001': {'loyalty_points': 10, 'wallet_balance': 5000}}, rider_id='__missing__', points=10)
    assert type(result).__name__ == 'tuple'

def test_redeem_loyalty_points_07_none_input_rider_id():
    result = redeem_loyalty_points(riders={'RID001': {'loyalty_points': 10, 'wallet_balance': 5000}}, rider_id=None, points=10)
    assert type(result).__name__ == 'tuple'

def test_redeem_loyalty_points_08_alternate_value_rider_id():
    result = redeem_loyalty_points(riders={'RID001': {'loyalty_points': 10, 'wallet_balance': 5000}}, rider_id='RID001_edge', points=10)
    assert type(result).__name__ == 'tuple'

def test_redeem_loyalty_points_09_zero_points():
    result = redeem_loyalty_points(riders={'RID001': {'loyalty_points': 10, 'wallet_balance': 5000}}, rider_id='RID001', points=0)
    assert type(result).__name__ == 'tuple'

def test_redeem_loyalty_points_10_one_points():
    result = redeem_loyalty_points(riders={'RID001': {'loyalty_points': 10, 'wallet_balance': 5000}}, rider_id='RID001', points=1)
    assert type(result).__name__ == 'tuple'
