import pytest
from promotions import apply_referral_bonus


def test_apply_referral_bonus_new_referrer():
    referrals = {}
    ok, msg = apply_referral_bonus(referrals, "ref1", "u1", 10)
    assert ok is True
    assert msg == "Referral bonus of 10 added"
    assert referrals["ref1"] == {"bonus": 10, "referred_users": ["u1"]}


def test_apply_referral_bonus_existing_referrer_new_user():
    referrals = {"ref1": {"bonus": 10, "referred_users": ["u1"]}}
    ok, msg = apply_referral_bonus(referrals, "ref1", "u2", 15.5)
    assert ok is True
    assert msg == "Referral bonus of 15.5 added"
    assert referrals["ref1"]["bonus"] == 25.5
    assert referrals["ref1"]["referred_users"] == ["u1", "u2"]


def test_apply_referral_bonus_already_referred():
    referrals = {"ref1": {"bonus": 10, "referred_users": ["u1"]}}
    ok, msg = apply_referral_bonus(referrals, "ref1", "u1", 20)
    assert ok is False
    assert msg == "Already referred"
    assert referrals["ref1"]["bonus"] == 10
    assert referrals["ref1"]["referred_users"] == ["u1"]


def test_apply_referral_bonus_zero_bonus():
    referrals = {}
    ok, msg = apply_referral_bonus(referrals, "ref1", "u1", 0)
    assert ok is True
    assert msg == "Referral bonus of 0 added"
    assert referrals["ref1"]["bonus"] == 0


def test_apply_referral_bonus_invalid_referrals_type():
    with pytest.raises(TypeError):
        apply_referral_bonus(None, "ref1", "u1", 10)
