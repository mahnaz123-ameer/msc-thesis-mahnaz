from account import get_account_type
import pytest


def test_get_account_type_normal():
    accounts = {
        "ACC-001": {"type": "savings", "balance": 1000},
        "ACC-002": {"type": "checking", "balance": 500},
    }
    assert get_account_type(accounts, "ACC-001") == "savings"
    assert get_account_type(accounts, "ACC-002") == "checking"


def test_get_account_type_missing_id():
    accounts = {
        "ACC-001": {"type": "savings", "balance": 1000},
    }
    assert get_account_type(accounts, "ACC-999") is None


def test_get_account_type_empty_accounts():
    accounts = {}
    assert get_account_type(accounts, "ACC-001") is None


def test_get_account_type_none_account_id():
    accounts = {
        "ACC-001": {"type": "savings", "balance": 1000},
    }
    assert get_account_type(accounts, None) is None


def test_get_account_type_missing_type_key():
    # Edge case: Account exists, but the inner dictionary lacks the "type" key
    accounts = {
        "ACC-001": {"balance": 1000},
    }
    with pytest.raises(KeyError):
        get_account_type(accounts, "ACC-001")
