import pytest
from account import calculate_total_deposits


def test_normal_accounts():
    accounts = {
        "acc1": {"balance": 100.0, "active": True},
        "acc2": {"balance": 250.5, "active": True},
        "acc3": {"balance": 50.0, "active": False},
    }
    assert calculate_total_deposits(accounts) == 350.5


def test_all_active_accounts():
    accounts = {
        "acc1": {"balance": 1000, "active": True},
        "acc2": {"balance": 2000, "active": True},
    }
    assert calculate_total_deposits(accounts) == 3000


def test_all_inactive_accounts():
    accounts = {
        "acc1": {"balance": 500.0, "active": False},
        "acc2": {"balance": 1200.0, "active": False},
    }
    assert calculate_total_deposits(accounts) == 0


def test_empty_accounts():
    accounts = {}
    assert calculate_total_deposits(accounts) == 0


def test_mixed_types_and_zero_balances():
    accounts = {
        "acc1": {"balance": 0, "active": True},
        "acc2": {"balance": -50, "active": True},  # overdraft / negative balance
        "acc3": {"balance": 100, "active": False},
    }
    assert calculate_total_deposits(accounts) == -50


def test_invalid_input_missing_keys():
    # If the dictionary values miss required keys, it should raise a KeyError
    accounts = {
        "acc1": {"balance": 100.0}  # missing 'active'
    }
    with pytest.raises(KeyError):
        calculate_total_deposits(accounts)


def test_invalid_input_type():
    # Passing something that is not a dictionary with .values() returning proper structure
    with pytest.raises(AttributeError):
        calculate_total_deposits(None)
