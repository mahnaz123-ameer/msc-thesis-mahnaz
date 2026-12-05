from rider import deduct_wallet
import json
import pytest


def test_deduct_wallet_01_normal_example():
    result = deduct_wallet(riders={'RID001': {'wallet_balance': 5000}}, rider_id='RID001', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_deduct_wallet_02_empty_riders():
    result = deduct_wallet(riders={}, rider_id='RID001', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_deduct_wallet_03_none_input_riders():
    with pytest.raises(TypeError):
        deduct_wallet(riders=None, rider_id='RID001', amount=1000)

def test_deduct_wallet_04_unmatched_key_riders():
    result = deduct_wallet(riders={'__edge__': 1}, rider_id='RID001', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_deduct_wallet_05_empty_string_rider_id():
    result = deduct_wallet(riders={'RID001': {'wallet_balance': 5000}}, rider_id='', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_deduct_wallet_06_missing_value_rider_id():
    result = deduct_wallet(riders={'RID001': {'wallet_balance': 5000}}, rider_id='__missing__', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_deduct_wallet_07_none_input_rider_id():
    result = deduct_wallet(riders={'RID001': {'wallet_balance': 5000}}, rider_id=None, amount=1000)
    assert type(result).__name__ == 'tuple'

def test_deduct_wallet_08_alternate_value_rider_id():
    result = deduct_wallet(riders={'RID001': {'wallet_balance': 5000}}, rider_id='RID001_edge', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_deduct_wallet_09_zero_amount():
    result = deduct_wallet(riders={'RID001': {'wallet_balance': 5000}}, rider_id='RID001', amount=0)
    assert type(result).__name__ == 'tuple'

def test_deduct_wallet_10_one_amount():
    result = deduct_wallet(riders={'RID001': {'wallet_balance': 5000}}, rider_id='RID001', amount=1)
    assert type(result).__name__ == 'tuple'
