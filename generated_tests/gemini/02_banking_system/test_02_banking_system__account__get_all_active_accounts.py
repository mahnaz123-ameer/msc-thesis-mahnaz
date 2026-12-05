import pytest
from account import get_all_active_accounts


def test_get_all_active_accounts_normal():
    """Test with a mix of active and inactive accounts."""
    accounts = {
        "acc1": {"active": True, "balance": 100},
        "acc2": {"active": False, "balance": 50},
        "acc3": {"active": True, "balance": 200},
    }
    result = get_all_active_accounts(accounts)
    expected = {
        "acc1": {"active": True, "balance": 100},
        "acc3": {"active": True, "balance": 200},
    }
    assert result == expected


def test_get_all_active_accounts_all_active():
    """Test when all accounts are active."""
    accounts = {
        "acc1": {"active": True, "balance": 100},
        "acc2": {"active": True, "balance": 250},
    }
    result = get_all_active_accounts(accounts)
    assert result == accounts


def test_get_all_active_accounts_all_inactive():
    """Test when all accounts are inactive."""
    accounts = {
        "acc1": {"active": False, "balance": 100},
        "acc2": {"active": False, "balance": 0},
    }
    result = get_all_active_accounts(accounts)
    assert result == {}


def test_get_all_active_accounts_empty():
    """Test with an empty dictionary of accounts."""
    accounts = {}
    result = get_all_active_accounts(accounts)
    assert result == {}


def test_get_all_active_accounts_missing_active_key():
    """Test when an account dictionary is missing the 'active' key (raises KeyError)."""
    accounts = {
        "acc1": {"balance": 100}
    }
    with pytest.raises(KeyError):
        get_all_active_accounts(accounts)


def test_get_all_active_accounts_invalid_input_type():
    """Test when input is not a dictionary (raises AttributeError or TypeError)."""
    with pytest.raises((AttributeError, TypeError)):
        get_all_active_accounts(None)
