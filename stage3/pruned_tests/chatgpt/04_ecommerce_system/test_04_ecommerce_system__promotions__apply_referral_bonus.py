from promotions import apply_referral_bonus
import json
import pytest



def test_apply_referral_bonus_02_empty_referrals():
    result = apply_referral_bonus(referrals={}, referrer_id='REF001', new_user_id='NU001', bonus_amount=1000)
    assert type(result).__name__ == 'tuple'

def test_apply_referral_bonus_03_none_input_referrals():
    with pytest.raises(TypeError):
        apply_referral_bonus(referrals=None, referrer_id='REF001', new_user_id='NU001', bonus_amount=1000)

def test_apply_referral_bonus_04_unmatched_key_referrals():
    result = apply_referral_bonus(referrals={'__edge__': 1}, referrer_id='REF001', new_user_id='NU001', bonus_amount=1000)
    assert type(result).__name__ == 'tuple'

def test_apply_referral_bonus_05_empty_string_referrer_id():
    result = apply_referral_bonus(referrals={'REF001': {'referred_users': [], 'bonus': 10}}, referrer_id='', new_user_id='NU001', bonus_amount=1000)
    assert type(result).__name__ == 'tuple'


def test_apply_referral_bonus_07_none_input_referrer_id():
    result = apply_referral_bonus(referrals={'REF001': {'referred_users': [], 'bonus': 10}}, referrer_id=None, new_user_id='NU001', bonus_amount=1000)
    assert type(result).__name__ == 'tuple'



