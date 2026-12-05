import pytest
from mobile_banking import check_monthly_transaction_limit


def test_wallet_not_found():
    wallets = {
        "wallet_1": {"monthly_total": 50000}
    }
    # Non-existent wallet_id should return False
    assert check_monthly_transaction_limit(wallets, "wallet_2") is False


def test_within_default_limit():
    wallets = {
        "wallet_1": {"monthly_total": 150000}
    }
    # 150,000 is less than the default daily_limit of 200,000
    assert check_monthly_transaction_limit(wallets, "wallet_1") is True


def test_exactly_at_default_limit():
    wallets = {
        "wallet_1": {"monthly_total": 200000}
    }
    # 200,000 equals the default daily_limit of 200,000
    assert check_monthly_transaction_limit(wallets, "wallet_1") is True


def test_exceeds_default_limit():
    wallets = {
        "wallet_1": {"monthly_total": 250000}
    }
    # 250,000 exceeds the default daily_limit of 200,000
    assert check_monthly_transaction_limit(wallets, "wallet_1") is False


def test_custom_limit_within():
    wallets = {
        "wallet_1": {"monthly_total": 50000}
    }
    # 50,000 is within custom limit of 100,000
    assert check_monthly_transaction_limit(wallets, "wallet_1", daily_limit=100000) is True


def test_custom_limit_exceeded():
    wallets = {
        "wallet_1": {"monthly_total": 150000}
    }
    # 150,000 exceeds custom limit of 100,000
    assert check_monthly_transaction_limit(wallets, "wallet_1", daily_limit=100000) is False


def test_missing_monthly_total_key():
    wallets = {
        "wallet_1": {}
    }
    # Wallet exists but lacks "monthly_total" key; defaults to 0, which is <= 200000
    assert check_monthly_transaction_limit(wallets, "wallet_1") is True


def test_zero_monthly_total():
    wallets = {
        "wallet_1": {"monthly_total": 0}
    }
    assert check_monthly_transaction_limit(wallets, "wallet_1") is True


def test_negative_monthly_total():
    wallets = {
        "wallet_1": {"monthly_total": -5000}
    }
    # Negative totals are less than or equal to the limit
    assert check_monthly_transaction_limit(wallets, "wallet_1") is True
