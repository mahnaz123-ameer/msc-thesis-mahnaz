from promotions import get_referral_earnings
import pytest


def test_referral_earnings_normal_case():
    referrals = {
        "user1": {"bonus": 50.0},
        "user2": {"bonus": 120.50}
    }
    assert get_referral_earnings(referrals, "user1") == 50.0
    assert get_referral_earnings(referrals, "user2") == 120.50


def test_referral_earnings_zero_bonus():
    referrals = {
        "user1": {"bonus": 0}
    }
    assert get_referral_earnings(referrals, "user1") == 0


def test_referral_earnings_user_not_found():
    referrals = {
        "user1": {"bonus": 50.0}
    }
    assert get_referral_earnings(referrals, "non_existent_user") == 0


def test_referral_earnings_empty_referrals():
    referrals = {}
    assert get_referral_earnings(referrals, "user1") == 0


def test_referral_earnings_invalid_user_id_type():
    referrals = {
        "123": {"bonus": 75.0}
    }
    # Passing an integer when keys are strings should return 0 safely
    assert get_referral_earnings(referrals, 123) == 0
