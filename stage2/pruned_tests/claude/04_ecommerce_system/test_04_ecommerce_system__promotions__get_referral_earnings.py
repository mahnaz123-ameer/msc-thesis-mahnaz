import pytest
from promotions import get_referral_earnings


def test_earnings_existing_user():
    assert get_referral_earnings({"u1": {"bonus": 150}}, "u1") == 150


def test_earnings_float_bonus():
    assert get_referral_earnings({"u1": {"bonus": 75.5}}, "u1") == 75.5


def test_earnings_zero_bonus():
    assert get_referral_earnings({"u1": {"bonus": 0}}, "u1") == 0


def test_earnings_missing_user():
    assert get_referral_earnings({"u1": {"bonus": 100}}, "u2") == 0


def test_earnings_empty_referrals():
    assert get_referral_earnings({}, "u1") == 0


def test_earnings_ignores_other_fields():
    referrals = {"u1": {"bonus": 50, "referred": ["u2", "u3"]}}
    assert get_referral_earnings(referrals, "u1") == 50


def test_earnings_missing_bonus_key_raises():
    with pytest.raises(KeyError):
        get_referral_earnings({"u1": {"referred": []}}, "u1")


def test_earnings_none_referrals_raises():
    with pytest.raises(TypeError):
        get_referral_earnings(None, "u1")
