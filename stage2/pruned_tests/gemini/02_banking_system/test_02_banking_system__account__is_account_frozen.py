import pytest
from account import is_account_frozen


def test_account_frozen_true():
    """Test when the account exists and is frozen."""
    accounts = {
        "acc_123": {"frozen": True, "balance": 100.0}
    }
    assert is_account_frozen(accounts, "acc_123") is True


def test_account_frozen_false():
    """Test when the account exists and is not frozen."""
    accounts = {
        "acc_123": {"frozen": False, "balance": 100.0}
    }
    assert is_account_frozen(accounts, "acc_123") is False


def test_account_not_found():
    """Test when the account ID does not exist in the accounts dictionary."""
    accounts = {
        "acc_123": {"frozen": True, "balance": 100.0}
    }
    assert is_account_frozen(accounts, "acc_999") is False


def test_empty_accounts_dictionary():
    """Test when the accounts dictionary is empty."""
    accounts = {}
    assert is_account_frozen(accounts, "acc_123") is False


def test_invalid_account_id_type():
    """Test when the account_id type is different from dictionary keys (e.g., int vs str)."""
    accounts = {
        123: {"frozen": True}
    }
    # Passing string instead of integer key
    assert is_account_frozen(accounts, "123") is False
