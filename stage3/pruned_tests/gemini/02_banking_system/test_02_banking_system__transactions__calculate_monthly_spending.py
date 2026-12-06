import pytest
from transactions import calculate_monthly_spending


def test_calculate_monthly_spending_normal_case():
    history = {
        "acc_123": [
            {"type": "deposit", "amount": 1000},
            {"type": "withdrawal", "amount": 50},
            {"type": "transfer_out", "amount": 100},
            {"type": "debit", "amount": 25},
            {"type": "transfer_in", "amount": 200},
        ]
    }
    # Expected spending: 50 + 100 + 25 = 175
    assert calculate_monthly_spending(history, "acc_123") == 175


def test_calculate_monthly_spending_no_spending_types():
    history = {
        "acc_456": [
            {"type": "deposit", "amount": 500},
            {"type": "transfer_in", "amount": 100},
        ]
    }
    assert calculate_monthly_spending(history, "acc_456") == 0


def test_calculate_monthly_spending_account_not_found():
    history = {
        "acc_123": [
            {"type": "withdrawal", "amount": 50},
        ]
    }
    assert calculate_monthly_spending(history, "non_existent_acc") == 0


def test_calculate_monthly_spending_empty_history():
    history = {}
    assert calculate_monthly_spending(history, "acc_123") == 0


def test_calculate_monthly_spending_empty_transaction_list():
    history = {
        "acc_123": []
    }
    assert calculate_monthly_spending(history, "acc_123") == 0


def test_calculate_monthly_spending_float_amounts():
    history = {
        "acc_123": [
            {"type": "withdrawal", "amount": 10.50},
            {"type": "debit", "amount": 4.25},
        ]
    }
    assert calculate_monthly_spending(history, "acc_123") == pytest.approx(14.75)


def test_calculate_monthly_spending_ignored_types():
    history = {
        "acc_123": [
            {"type": "unknown_type", "amount": 500},
            {"type": "fee", "amount": 15},
            {"type": "withdrawal", "amount": 100},
        ]
    }
    # Only "withdrawal" should be counted
    assert calculate_monthly_spending(history, "acc_123") == 100
