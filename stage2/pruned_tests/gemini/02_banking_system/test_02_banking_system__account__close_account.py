from account import close_account
import pytest


def test_close_account_success():
    # Normal case: active account with 0 balance
    accounts = {
        "ACC123": {
            "active": True,
            "balance": 0.0,
        }
    }
    success, message = close_account(accounts, "ACC123")
    assert success is True
    assert message == "Account closed"
    assert accounts["ACC123"]["active"] is False


def test_close_account_not_found():
    # Invalid input: account_id does not exist in accounts dictionary
    accounts = {
        "ACC123": {
            "active": True,
            "balance": 0.0,
        }
    }
    success, message = close_account(accounts, "NONEXISTENT")
    assert success is False
    assert message == "Account not found"


def test_close_account_already_closed():
    # Edge case: account exists but is already inactive
    accounts = {
        "ACC123": {
            "active": False,
            "balance": 0.0,
        }
    }
    success, message = close_account(accounts, "ACC123")
    assert success is False
    assert message == "Account already closed"


def test_close_account_balance_greater_than_zero():
    # Edge case: account has remaining positive balance
    accounts = {
        "ACC123": {
            "active": True,
            "balance": 50.0,
        }
    }
    success, message = close_account(accounts, "ACC123")
    assert success is False
    assert message == "Please withdraw remaining balance before closing"
    assert accounts["ACC123"]["active"] is True  # Status should remain unchanged
