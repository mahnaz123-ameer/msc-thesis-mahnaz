import pytest
from transactions import calculate_average_transaction


def test_calculate_average_transaction_normal():
    # Normal case with multiple transactions
    history = {
        "acc_1": [
            {"amount": 100.0},
            {"amount": 200.0},
            {"amount": 150.0},
        ]
    }
    assert calculate_average_transaction(history, "acc_1") == 150.0


def test_calculate_average_transaction_single():
    # Single transaction case
    history = {
        "acc_1": [
            {"amount": 75.50},
        ]
    }
    assert calculate_average_transaction(history, "acc_1") == 75.50


def test_calculate_average_transaction_rounding():
    # Case requiring rounding to 2 decimal places
    history = {
        "acc_1": [
            {"amount": 10.0},
            {"amount": 20.0},
            {"amount": 20.0},
        ]
    }
    # Sum is 50, len is 3, 50/3 = 16.6666... -> rounds to 16.67
    assert calculate_average_transaction(history, "acc_1") == 16.67


def test_calculate_average_transaction_empty_list():
    # Account exists but has no transactions
    history = {
        "acc_1": []
    }
    assert calculate_average_transaction(history, "acc_1") == 0.0


def test_calculate_average_transaction_missing_account():
    # Account ID does not exist in history
    history = {
        "acc_1": [
            {"amount": 100.0}
        ]
    }
    assert calculate_average_transaction(history, "acc_2") == 0.0


def test_calculate_average_transaction_empty_history():
    # History dictionary is completely empty
    history = {}
    assert calculate_average_transaction(history, "acc_1") == 0.0


def test_calculate_average_transaction_negative_amounts():
    # Transactions including negative amounts (withdrawals/debits)
    history = {
        "acc_1": [
            {"amount": -50.0},
            {"amount": 150.0},
        ]
    }
    # Sum is 100, len is 2, average is 50.0
    assert calculate_average_transaction(history, "acc_1") == 50.0
