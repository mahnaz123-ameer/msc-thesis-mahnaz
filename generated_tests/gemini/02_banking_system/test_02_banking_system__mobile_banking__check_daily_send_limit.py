import pytest
from mobile_banking import check_daily_send_limit

def test_wallet_not_found():
    wallets = {
        "wallet_1": {"sent_today": 1000}
    }
    # Wallet ID does not exist in wallets dictionary
    assert check_daily_send_limit(wallets, "wallet_2", 500) is False

def test_within_daily_limit():
    wallets = {
        "wallet_1": {"sent_today": 10000}
    }
    # 10000 + 5000 = 15000 <= 25000 (default limit)
    assert check_daily_send_limit(wallets, "wallet_1", 5000) is True

def test_exactly_at_daily_limit():
    wallets = {
        "wallet_1": {"sent_today": 20000}
    }
    # 20000 + 5000 = 25000 <= 25000 (default limit)
    assert check_daily_send_limit(wallets, "wallet_1", 5000) is True

def test_exceeds_daily_limit():
    wallets = {
        "wallet_1": {"sent_today": 20000}
    }
    # 20000 + 5001 = 25001 > 25000 (default limit)
    assert check_daily_send_limit(wallets, "wallet_1", 5001) is False

def test_custom_daily_limit():
    wallets = {
        "wallet_1": {"sent_today": 4000}
    }
    # 4000 + 2000 = 6000 <= 5000 (custom limit exceeded)
    assert check_daily_send_limit(wallets, "wallet_1", 2000, daily_limit=5000) is False

    # 4000 + 1000 = 5000 <= 5000 (custom limit exactly met)
    assert check_daily_send_limit(wallets, "wallet_1", 1000, daily_limit=5000) is True

def test_wallet_missing_sent_today_key():
    wallets = {
        "wallet_1": {}
    }
    # 'sent_today' defaults to 0, so 0 + 1000 <= 25000
    assert check_daily_send_limit(wallets, "wallet_1", 1000) is True

def test_zero_and_negative_amounts():
    wallets = {
        "wallet_1": {"sent_today": 5000}
    }
    # Zero amount should be allowed and not change limit check
    assert check_daily_send_limit(wallets, "wallet_1", 0) is True

    # Negative amount (e.g., refund/correction) should be allowed
    assert check_daily_send_limit(wallets, "wallet_1", -1000) is True
