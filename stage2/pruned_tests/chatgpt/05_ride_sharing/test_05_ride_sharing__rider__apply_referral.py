from rider import apply_referral
import json
import pytest


def test_apply_referral_01_normal_example():
    result = apply_referral(riders={'NR001': {'wallet_balance': 5000}}, referrer_id='REF001', new_rider_id='NR001')
    assert type(result).__name__ == 'tuple'

def test_apply_referral_02_empty_riders():
    result = apply_referral(riders={}, referrer_id='REF001', new_rider_id='NR001')
    assert type(result).__name__ == 'tuple'

def test_apply_referral_03_none_input_riders():
    with pytest.raises(TypeError):
        apply_referral(riders=None, referrer_id='REF001', new_rider_id='NR001')

def test_apply_referral_04_unmatched_key_riders():
    result = apply_referral(riders={'__edge__': 1}, referrer_id='REF001', new_rider_id='NR001')
    assert type(result).__name__ == 'tuple'

def test_apply_referral_05_empty_string_referrer_id():
    result = apply_referral(riders={'NR001': {'wallet_balance': 5000}}, referrer_id='', new_rider_id='NR001')
    assert type(result).__name__ == 'tuple'

def test_apply_referral_06_missing_value_referrer_id():
    result = apply_referral(riders={'NR001': {'wallet_balance': 5000}}, referrer_id='__missing__', new_rider_id='NR001')
    assert type(result).__name__ == 'tuple'

def test_apply_referral_07_none_input_referrer_id():
    result = apply_referral(riders={'NR001': {'wallet_balance': 5000}}, referrer_id=None, new_rider_id='NR001')
    assert type(result).__name__ == 'tuple'

def test_apply_referral_08_alternate_value_referrer_id():
    result = apply_referral(riders={'NR001': {'wallet_balance': 5000}}, referrer_id='REF001_edge', new_rider_id='NR001')
    assert type(result).__name__ == 'tuple'

def test_apply_referral_09_empty_string_new_rider_id():
    result = apply_referral(riders={'NR001': {'wallet_balance': 5000}}, referrer_id='REF001', new_rider_id='')
    assert type(result).__name__ == 'tuple'

def test_apply_referral_10_missing_value_new_rider_id():
    result = apply_referral(riders={'NR001': {'wallet_balance': 5000}}, referrer_id='REF001', new_rider_id='__missing__')
    assert type(result).__name__ == 'tuple'
