import pytest
from account import freeze_account


def test_freeze_account_success_default_reason():
    """Test successfully freezing an active account with the default reason."""
    accounts = {
        "acc_123": {"frozen": False, "balance": 100}
    }
    success, message = freeze_account(accounts, "acc_123")
    
    assert success is True
    assert accounts["acc_123"]["frozen"] is True
    assert message == "Account frozen: Suspicious activity"


def test_freeze_account_success_custom_reason():
    """Test successfully freezing an active account with a custom reason."""
    accounts = {
        "acc_123": {"frozen": False, "balance": 500}
    }
    success, message = freeze_account(accounts, "acc_123", reason="User requested freeze")
    
    assert success is True
    assert accounts["acc_123"]["frozen"] is True
    assert message == "Account frozen: User requested freeze"


def test_freeze_account_not_found():
    """Test attempting to freeze an account that does not exist in the accounts dictionary."""
    accounts = {
        "acc_123": {"frozen": False, "balance": 100}
    }
    success, message = freeze_account(accounts, "non_existent_acc")
    
    assert success is False
    assert message == "Account not found"


def test_freeze_account_already_frozen():
    """Test attempting to freeze an account that is already frozen."""
    accounts = {
        "acc_123": {"frozen": True, "balance": 100}
    }
    success, message = freeze_account(accounts, "acc_123")
    
    assert success is False
    assert accounts["acc_123"]["frozen"] is True
    assert message == "Account already frozen"


def test_freeze_account_empty_accounts_dict():
    """Test attempting to freeze an account in an empty dictionary."""
    accounts = {}
    success, message = freeze_account(accounts, "acc_123")
    
    assert success is False
    assert message == "Account not found"
