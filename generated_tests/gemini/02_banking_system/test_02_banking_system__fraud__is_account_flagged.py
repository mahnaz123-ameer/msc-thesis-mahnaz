import pytest
from fraud import is_account_flagged

def test_account_not_in_database():
    accounts = {
        "acc_1": {"flagged": True}
    }
    # Account ID does not exist in accounts
    assert is_account_flagged(accounts, "acc_2") is False

def test_account_flagged_true():
    accounts = {
        "acc_1": {"flagged": True},
        "acc_2": {"flagged": False}
    }
    # Account is explicitly flagged True
    assert is_account_flagged(accounts, "acc_1") is True

def test_account_flagged_false():
    accounts = {
        "acc_1": {"flagged": True},
        "acc_2": {"flagged": False}
    }
    # Account is explicitly flagged False
    assert is_account_flagged(accounts, "acc_2") is False

def test_account_missing_flagged_key():
    accounts = {
        "acc_1": {"balance": 1000}  # 'flagged' key is missing
    }
    # Should default to False when 'flagged' key is absent
    assert is_account_flagged(accounts, "acc_1") is False

def test_empty_accounts_dictionary():
    accounts = {}
    assert is_account_flagged(accounts, "acc_1") is False

def test_invalid_account_id_type():
    accounts = {
        "acc_1": {"flagged": True}
    }
    # Passing an integer when keys are strings
    assert is_account_flagged(accounts, 1) is False
