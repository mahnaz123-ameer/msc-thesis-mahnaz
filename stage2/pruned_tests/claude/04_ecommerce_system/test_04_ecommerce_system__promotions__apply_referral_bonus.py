import pytest
from promotions import apply_referral_bonus


def test_first_referral_creates_entry():
    referrals = {}
    assert apply_referral_bonus(referrals, "u1", "u2", 100) == (True, "Referral bonus of 100 added")
    assert referrals == {"u1": {"bonus": 100, "referred_users": ["u2"]}}


def test_bonus_accumulates():
    referrals = {}
    apply_referral_bonus(referrals, "u1", "u2", 100)
    apply_referral_bonus(referrals, "u1", "u3", 50)
    assert referrals["u1"]["bonus"] == 150
    assert referrals["u1"]["referred_users"] == ["u2", "u3"]


def test_existing_referrer():
    referrals = {"u1": {"bonus": 20, "referred_users": ["u9"]}}
    assert apply_referral_bonus(referrals, "u1", "u2", 30)[0] is True
    assert referrals["u1"]["bonus"] == 50


def test_already_referred():
    referrals = {"u1": {"bonus": 100, "referred_users": ["u2"]}}
    assert apply_referral_bonus(referrals, "u1", "u2", 100) == (False, "Already referred")
    assert referrals["u1"]["bonus"] == 100
    assert referrals["u1"]["referred_users"] == ["u2"]


def test_same_new_user_different_referrers():
    referrals = {}
    assert apply_referral_bonus(referrals, "u1", "u3", 10)[0] is True
    assert apply_referral_bonus(referrals, "u2", "u3", 10)[0] is True


def test_zero_bonus():
    referrals = {}
    assert apply_referral_bonus(referrals, "u1", "u2", 0) == (True, "Referral bonus of 0 added")
    assert referrals["u1"]["bonus"] == 0


def test_float_bonus_message():
    referrals = {}
    assert apply_referral_bonus(referrals, "u1", "u2", 12.5)[1] == "Referral bonus of 12.5 added"


def test_entry_created_even_if_duplicate_check_fails_later():
    referrals = {}
    apply_referral_bonus(referrals, "u1", "u2", 10)
    apply_referral_bonus(referrals, "u1", "u2", 10)
    assert referrals["u1"]["bonus"] == 10


def test_non_numeric_bonus_raises():
    with pytest.raises(TypeError):
        apply_referral_bonus({}, "u1", "u2", "100")
