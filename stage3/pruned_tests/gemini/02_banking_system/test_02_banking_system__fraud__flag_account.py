import pytest
from fraud import flag_account


def test_flag_account_success():
    accounts = {
        "acc_001": {"flagged": False, "flag_reason": None, "balance": 1000}
    }
    success, message = flag_account(accounts, "acc_001", "Suspicious activity")
    
    assert success is True
    assert message == "Account flagged: Suspicious activity"
    assert accounts["acc_001"]["flagged"] is True
    assert accounts["acc_001"]["flag_reason"] == "Suspicious activity"


def test_flag_account_not_found():
    accounts = {
        "acc_001": {"flagged": False, "flag_reason": None}
    }
    success, message = flag_account(accounts, "acc_999", "Fraudulent charge")
    
    assert success is False
    assert message == "Account not found"
    # Ensure existing accounts are untouched
    assert accounts["acc_001"]["flagged"] is False


def test_flag_account_already_flagged():
    accounts = {
        "acc_002": {"flagged": True, "flag_reason": "Previous warning"}
    }
    success, message = flag_account(accounts, "acc_002", "New suspicious activity")
    
    assert success is True
    assert message == "Account flagged: New suspicious activity"
    assert accounts["acc_002"]["flagged"] is True
    assert accounts["acc_002"]["flag_reason"] == "New suspicious activity"


def test_flag_account_empty_accounts_dict():
    accounts = {}
    success, message = flag_account(accounts, "acc_001", "Money laundering")
    
    assert success is False
    assert message == "Account not found"
    assert len(accounts) == 0


def test_flag_account_empty_reason():
    accounts = {
        "acc_003": {"flagged": False, "flag_reason": None}
    }
    success, message = flag_account(accounts, "acc_003", "")
    
    assert success is True
    assert message == "Account flagged: "
    assert accounts["acc_003"]["flagged"] is True
    assert accounts["acc_003"]["flag_reason"] == ""
