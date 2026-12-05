import pytest
from transactions import calculate_total_debits


def test_calculate_total_debits_normal():
    history = {
        "acc_1": [
            {"type": "withdrawal", "amount": 100.0},
            {"type": "deposit", "amount": 500.0},
            {"type": "transfer_out", "amount": 50.0},
            {"type": "debit", "amount": 25.0},
            {"type": "transfer_in", "amount": 200.0},
        ]
    }
    # 100.0 (withdrawal) + 50.0 (transfer_out) + 25.0 (debit) = 175.0
    assert calculate_total_debits(history, "acc_1") == 175.0


def test_calculate_total_debits_empty_history():
    history = {}
    assert calculate_total_debits(history, "acc_1") == 0.0


def test_calculate_total_debits_account_not_in_history():
    history = {
        "acc_2": [
            {"type": "withdrawal", "amount": 100.0}
        ]
    }
    assert calculate_total_debits(history, "acc_1") == 0.0


def test_calculate_total_debits_empty_transaction_list():
    history = {
        "acc_1": []
    }
    assert calculate_total_debits(history, "acc_1") == 0.0


def test_calculate_total_debits_only_credits():
    history = {
        "acc_1": [
            {"type": "deposit", "amount": 1000.0},
            {"type": "transfer_in", "amount": 250.0},
        ]
    }
    assert calculate_total_debits(history, "acc_1") == 0.0


def test_calculate_total_debits_integer_amounts():
    history = {
        "acc_1": [
            {"type": "withdrawal", "amount": 100},
            {"type": "debit", "amount": 50},
        ]
    }
    assert calculate_total_debits(history, "acc_1") == 150
