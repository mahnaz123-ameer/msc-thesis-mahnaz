from account import unfreeze_account
import pytest


def test_unfreeze_account_success():
    accounts = {
        "123": {"frozen": True, "balance": 100}
    }
    success, message = unfreeze_account(accounts, "123")
    assert success is True
    assert message == "Account unfrozen"
    assert accounts["123"]["frozen"] is False


def test_unfreeze_account_not_found():
    accounts = {
        "123": {"frozen": True, "balance": 100}
    }
    success, message = unfreeze_account(accounts, "999")
    assert success is False
    assert message == "Account not found"


def test_unfreeze_account_not_frozen():
    accounts = {
        "123": {"frozen": False, "balance": 100}
    }
    success, message = unfreeze_account(accounts, "123")
    assert success is False
    assert message == "Account is not frozen"
    assert accounts["123"]["frozen"] is False


def test_unfreeze_account_empty_accounts():
    accounts = {}
    success, message = unfreeze_account(accounts, "123")
    assert success is False
    assert message == "Account not found"


def test_unfreeze_account_multiple_accounts():
    accounts = {
        "123": {"frozen": False, "balance": 50},
        "456": {"frozen": True, "balance": 200},
        "789": {"frozen": True, "balance": 0}
    }
    success, message = unfreeze_account(accounts, "456")
    assert success is True
    assert message == "Account unfrozen"
    assert accounts["456"]["frozen"] is False
    # Ensure other accounts remain unchanged
    assert accounts["123"]["frozen"] is False
    assert accounts["789"]["frozen"] is True
