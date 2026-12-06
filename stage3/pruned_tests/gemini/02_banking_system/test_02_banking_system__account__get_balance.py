import pytest
from account import get_balance

def test_get_balance_normal_case():
    accounts = {
        "acc1": {"active": True, "balance": 150.50},
        "acc2": {"active": True, "balance": 0.0}
    }
    assert get_balance(accounts, "acc1") == 150.50
    assert get_balance(accounts, "acc2") == 0.0

def test_get_balance_inactive_account():
    accounts = {
        "acc1": {"active": False, "balance": 500.00}
    }
    assert get_balance(accounts, "acc1") is None

def test_get_balance_account_not_found():
    accounts = {
        "acc1": {"active": True, "balance": 100.0}
    }
    assert get_balance(accounts, "nonexistent") is None

def test_get_balance_empty_accounts():
    accounts = {}
    assert get_balance(accounts, "acc1") is None

def test_get_balance_negative_balance():
    accounts = {
        "acc1": {"active": True, "balance": -50.25}
    }
    assert get_balance(accounts, "acc1") == -50.25
