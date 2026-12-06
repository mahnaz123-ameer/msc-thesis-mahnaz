import pytest
from rider import apply_referral


def make_riders():
    return {
        "u1": {"wallet_balance": 100},
        "u2": {"wallet_balance": 0},
    }


def test_default_bonus():
    riders = make_riders()
    assert apply_referral(riders, "u1", "u2") == (True, "Referral bonus of 50 given to both")
    assert riders["u1"]["wallet_balance"] == 150
    assert riders["u2"]["wallet_balance"] == 50


def test_custom_bonus():
    riders = make_riders()
    ok, msg = apply_referral(riders, "u1", "u2", bonus=25)
    assert ok is True
    assert msg == "Referral bonus of 25 given to both"
    assert riders["u1"]["wallet_balance"] == 125
    assert riders["u2"]["wallet_balance"] == 25


def test_float_bonus():
    riders = make_riders()
    apply_referral(riders, "u1", "u2", bonus=12.5)
    assert riders["u2"]["wallet_balance"] == 12.5


def test_zero_bonus():
    riders = make_riders()
    ok, _ = apply_referral(riders, "u1", "u2", bonus=0)
    assert ok is True
    assert riders["u1"]["wallet_balance"] == 100


def test_referrer_not_found():
    riders = make_riders()
    assert apply_referral(riders, "x", "u2") == (False, "Rider not found")
    assert riders["u2"]["wallet_balance"] == 0


def test_new_rider_not_found():
    riders = make_riders()
    assert apply_referral(riders, "u1", "x") == (False, "Rider not found")
    assert riders["u1"]["wallet_balance"] == 100


def test_both_not_found():
    assert apply_referral({}, "a", "b") == (False, "Rider not found")


def test_self_referral_gets_double():
    riders = make_riders()
    apply_referral(riders, "u1", "u1")
    assert riders["u1"]["wallet_balance"] == 200


def test_missing_wallet_raises():
    with pytest.raises(KeyError):
        apply_referral({"u1": {}, "u2": {}}, "u1", "u2")


def test_string_bonus_raises():
    with pytest.raises(TypeError):
        apply_referral(make_riders(), "u1", "u2", bonus="50")
