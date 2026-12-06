import pytest
from account import get_transaction_count


def test_account_with_multiple_transactions():
    accounts = {
        "acc1": {
            "transactions": [
                {"type": "deposit", "amount": 100},
                {"type": "withdrawal", "amount": 50},
                {"type": "deposit", "amount": 200},
            ]
        }
    }
    assert get_transaction_count(accounts, "acc1") == 3


def test_account_with_single_transaction():
    accounts = {
        "acc1": {
            "transactions": [
                {"type": "deposit", "amount": 500}
            ]
        }
    }
    assert get_transaction_count(accounts, "acc1") == 1


def test_account_with_no_transactions():
    accounts = {
        "acc1": {
            "transactions": []
        }
    }
    assert get_transaction_count(accounts, "acc1") == 0


def test_account_id_not_in_accounts():
    accounts = {
        "acc1": {
            "transactions": [{"type": "deposit", "amount": 100}]
        }
    }
    assert get_transaction_count(accounts, "non_existent_acc") == 0


def test_empty_accounts_dictionary():
    accounts = {}
    assert get_transaction_count(accounts, "acc1") == 0


def test_multiple_accounts():
    accounts = {
        "acc1": {
            "transactions": [{"type": "deposit", "amount": 100}]
        },
        "acc2": {
            "transactions": [
                {"type": "deposit", "amount": 50},
                {"type": "withdrawal", "amount": 20},
            ]
        },
        "acc3": {
            "transactions": []
        }
    }
    assert get_transaction_count(accounts, "acc1") == 1
    assert get_transaction_count(accounts, "acc2") == 2
    assert get_transaction_count(accounts, "acc3") == 0
    assert get_transaction_count(accounts, "acc999") == 0
