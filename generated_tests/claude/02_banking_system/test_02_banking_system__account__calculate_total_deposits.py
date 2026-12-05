import pytest
from account import calculate_total_deposits


def test_sums_active_accounts_only():
    accounts = {
        "A1": {"balance": 1000, "active": True},
        "A2": {"balance": 500, "active": False},
        "A3": {"balance": 2500, "active": True},
    }
    assert calculate_total_deposits(accounts) == 3500


def test_single_active_account():
    assert calculate_total_deposits({"A1": {"balance": 750, "active": True}}) == 750


def test_all_inactive_returns_zero():
    accounts = {"A1": {"balance": 100, "active": False}, "A2": {"balance": 200, "active": False}}
    assert calculate_total_deposits(accounts) == 0


def test_empty_accounts_returns_zero():
    assert calculate_total_deposits({}) == 0


def test_zero_balances():
    accounts = {"A1": {"balance": 0, "active": True}, "A2": {"balance": 0, "active": True}}
    assert calculate_total_deposits(accounts) == 0


def test_float_balances():
    accounts = {"A1": {"balance": 100.25, "active": True}, "A2": {"balance": 99.75, "active": True}}
    assert calculate_total_deposits(accounts) == pytest.approx(200.0)


def test_negative_balance_is_included():
    accounts = {"A1": {"balance": -50, "active": True}, "A2": {"balance": 100, "active": True}}
    assert calculate_total_deposits(accounts) == 50


def test_does_not_mutate_input():
    accounts = {"A1": {"balance": 10, "active": True}}
    calculate_total_deposits(accounts)
    assert accounts == {"A1": {"balance": 10, "active": True}}


def test_missing_balance_key_on_active_raises():
    with pytest.raises(KeyError):
        calculate_total_deposits({"A1": {"active": True}})


def test_missing_balance_key_on_inactive_is_ignored():
    assert calculate_total_deposits({"A1": {"active": False}}) == 0


def test_missing_active_key_raises():
    with pytest.raises(KeyError):
        calculate_total_deposits({"A1": {"balance": 10}})


def test_non_numeric_balance_raises():
    with pytest.raises(TypeError):
        calculate_total_deposits({"A1": {"balance": "100", "active": True}})


def test_none_accounts_raises():
    with pytest.raises(AttributeError):
        calculate_total_deposits(None)
