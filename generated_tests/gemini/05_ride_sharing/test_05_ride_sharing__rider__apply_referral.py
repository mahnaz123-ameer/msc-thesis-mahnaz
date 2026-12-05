import pytest
from rider import apply_referral


def test_apply_referral_normal_and_custom_bonus():
    riders = {"U1": {"wallet_balance": 10}, "U2": {"wallet_balance": 0}}
    ok, msg = apply_referral(riders, "U1", "U2")
    assert ok is True
    assert msg == "Referral bonus of 50 given to both"
    assert riders["U1"]["wallet_balance"] == 60
    assert riders["U2"]["wallet_balance"] == 50

    ok2, msg2 = apply_referral(riders, "U1", "U2", bonus=25)
    assert ok2 is True
    assert msg2 == "Referral bonus of 25 given to both"
    assert riders["U1"]["wallet_balance"] == 85
    assert riders["U2"]["wallet_balance"] == 75


def test_apply_referral_missing_rider():
    riders = {"U1": {"wallet_balance": 0}}
    assert apply_referral(riders, "U1", "U2") == (False, "Rider not found")
    assert apply_referral(riders, "U2", "U1") == (False, "Rider not found")
    assert apply_referral({}, "U1", "U2") == (False, "Rider not found")


def test_apply_referral_zero_bonus():
    riders = {"U1": {"wallet_balance": 10}, "U2": {"wallet_balance": 20}}
    ok, _ = apply_referral(riders, "U1", "U2", bonus=0)
    assert ok is True
    assert riders["U1"]["wallet_balance"] == 10
    assert riders["U2"]["wallet_balance"] == 20
