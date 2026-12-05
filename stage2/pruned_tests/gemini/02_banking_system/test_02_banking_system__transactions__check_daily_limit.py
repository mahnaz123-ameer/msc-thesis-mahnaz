import pytest
from transactions import check_daily_limit

def test_check_daily_limit_within_limit():
    # Normal case: total today plus new amount is well below the limit
    history = {
        "acc1": [
            {"type": "withdrawal", "amount": 10000},
            {"type": "deposit", "amount": 5000},  # should be ignored
            {"type": "transfer_out", "amount": 15000}
        ]
    }
    # Current total for relevant types = 10000 + 15000 = 25000
    # New amount = 10000 -> 35000 <= 50000 -> True
    assert check_daily_limit(history, "acc1", 10000) is True

def test_check_daily_limit_exact_limit():
    # Edge case: total today plus new amount equals the default limit exactly
    history = {
        "acc1": [
            {"type": "withdrawal", "amount": 40000}
        ]
    }
    # Current total = 40000
    # New amount = 10000 -> 50000 <= 50000 -> True
    assert check_daily_limit(history, "acc1", 10000) is True

def test_check_daily_limit_exceeded():
    # Edge case: total today plus new amount exceeds the limit
    history = {
        "acc1": [
            {"type": "withdrawal", "amount": 40000}
        ]
    }
    # Current total = 40000
    # New amount = 10001 -> 50001 <= 50000 -> False
    assert check_daily_limit(history, "acc1", 10001) is False

def test_check_daily_limit_custom_limit():
    # Normal case: passing a custom daily_limit argument
    history = {
        "acc1": [
            {"type": "withdrawal", "amount": 2000}
        ]
    }
    # Current total = 2000
    # Custom limit = 5000
    assert check_daily_limit(history, "acc1", 3000, daily_limit=5000) is True
    assert check_daily_limit(history, "acc1", 3001, daily_limit=5000) is False

def test_check_daily_limit_account_not_in_history():
    # Invalid/Edge input: account_id does not exist in history dictionary
    history = {}
    # Current total = 0
    assert check_daily_limit(history, "unknown_acc", 10000) is True
    assert check_daily_limit(history, "unknown_acc", 60000) is False

def test_check_daily_limit_ignores_other_transaction_types():
    # Edge case: deposits and other types should not affect the withdrawal/transfer limit
    history = {
        "acc1": [
            {"type": "deposit", "amount": 100000},
            {"type": "fee", "amount": 500},
            {"type": "interest", "amount": 100}
        ]
    }
    # Relevant total = 0
    assert check_daily_limit(history, "acc1", 60000) is False
    assert check_daily_limit(history, "acc1", 50000) is True

def test_check_daily_limit_zero_amounts():
    # Edge case: zero new amount and empty history
    history = {"acc1": []}
    assert check_daily_limit(history, "acc1", 0) is True
