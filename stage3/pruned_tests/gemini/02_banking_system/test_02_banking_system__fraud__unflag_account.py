import pytest
from fraud import unflag_account


def test_unflag_account_success_with_reason():
    accounts = {
        "acc_123": {
            "flagged": True,
            "flag_reason": "Suspicious activity"
        }
    }
    success, message = unflag_account(accounts, "acc_123")
    
    assert success is True
    assert message == "Account unflagged"
    assert accounts["acc_123"]["flagged"] is False
    assert "flag_reason" not in accounts["acc_123"]


def test_unflag_account_success_without_reason():
    accounts = {
        "acc_456": {
            "flagged": True
        }
    }
    success, message = unflag_account(accounts, "acc_456")
    
    assert success is True
    assert message == "Account unflagged"
    assert accounts["acc_456"]["flagged"] is False
    assert "flag_reason" not in accounts["acc_456"]


def test_unflag_account_already_unflagged():
    accounts = {
        "acc_789": {
            "flagged": False
        }
    }
    success, message = unflag_account(accounts, "acc_789")
    
    assert success is True
    assert message == "Account unflagged"
    assert accounts["acc_789"]["flagged"] is False


def test_unflag_account_not_found():
    accounts = {
        "acc_123": {
            "flagged": True,
            "flag_reason": "Fraud"
        }
    }
    success, message = unflag_account(accounts, "non_existent_acc")
    
    assert success is False
    assert message == "Account not found"
    # Ensure original account remains unchanged
    assert accounts["acc_123"]["flagged"] is True
    assert accounts["acc_123"]["flag_reason"] == "Fraud"


def test_unflag_account_empty_accounts():
    accounts = {}
    success, message = unflag_account(accounts, "acc_123")
    
    assert success is False
    assert message == "Account not found"
    assert accounts == {}
