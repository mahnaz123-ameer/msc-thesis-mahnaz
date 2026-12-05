import pytest
from transactions import get_largest_transaction


def test_get_largest_transaction_normal():
    history = {
        "acc_1": [
            {"amount": 50.0},
            {"amount": 200.0},
            {"amount": 100.0},
        ]
    }
    result = get_largest_transaction(history, "acc_1")
    assert result == {"amount": 200.0}


def test_get_largest_transaction_negative_amounts():
    history = {
        "acc_2": [
            {"amount": -50.0},
            {"amount": -10.0},
            {"amount": -100.0},
        ]
    }
    result = get_largest_transaction(history, "acc_2")
    assert result == {"amount": -10.0}


def test_get_largest_transaction_single_transaction():
    history = {
        "acc_3": [
            {"amount": 450.50},
        ]
    }
    result = get_largest_transaction(history, "acc_3")
    assert result == {"amount": 450.50}


def test_get_largest_transaction_empty_history_for_account():
    history = {
        "acc_4": []
    }
    result = get_largest_transaction(history, "acc_4")
    assert result is None


def test_get_largest_transaction_account_not_found():
    history = {
        "acc_1": [
            {"amount": 100.0},
        ]
    }
    result = get_largest_transaction(history, "non_existent_acc")
    assert result is None


def test_get_largest_transaction_with_extra_keys():
    history = {
        "acc_5": [
            {"amount": 10.0, "type": "debit", "currency": "USD"},
            {"amount": 500.0, "type": "credit", "currency": "USD"},
            {"amount": 250.0, "type": "debit", "currency": "USD"},
        ]
    }
    result = get_largest_transaction(history, "acc_5")
    assert result == {"amount": 500.0, "type": "credit", "currency": "USD"}
