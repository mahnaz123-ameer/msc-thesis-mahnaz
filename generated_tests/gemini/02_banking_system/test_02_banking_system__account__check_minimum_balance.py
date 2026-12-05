import pytest
from account import check_minimum_balance


def test_account_not_found():
    accounts = {
        "acc1": {"type": "savings", "balance": 600}
    }
    assert check_minimum_balance(accounts, "nonexistent") is False


def test_savings_account_meets_minimum():
    accounts = {
        "acc1": {"type": "savings", "balance": 500}
    }
    assert check_minimum_balance(accounts, "acc1") is True


def test_savings_account_above_minimum():
    accounts = {
        "acc1": {"type": "savings", "balance": 1000}
    }
    assert check_minimum_balance(accounts, "acc1") is True


def test_savings_account_below_minimum():
    accounts = {
        "acc1": {"type": "savings", "balance": 499}
    }
    assert check_minimum_balance(accounts, "acc1") is False


def test_current_account_meets_minimum():
    accounts = {
        "acc2": {"type": "current", "balance": 1000}
    }
    assert check_minimum_balance(accounts, "acc2") is True


def test_current_account_below_minimum():
    accounts = {
        "acc2": {"type": "current", "balance": 999}
    }
    assert check_minimum_balance(accounts, "acc2") is False


def test_fixed_deposit_account_meets_minimum():
    accounts = {
        "acc3": {"type": "fixed_deposit", "balance": 5000}
    }
    assert check_minimum_balance(accounts, "acc3") is True


def test_fixed_deposit_account_below_minimum():
    accounts = {
        "acc3": {"type": "fixed_deposit", "balance": 4999}
    }
    assert check_minimum_balance(accounts, "acc3") is False


def test_student_account_zero_balance():
    accounts = {
        "acc4": {"type": "student", "balance": 0}
    }
    assert check_minimum_balance(accounts, "acc4") is True


def test_student_account_positive_balance():
    accounts = {
        "acc4": {"type": "student", "balance": 50}
    }
    assert check_minimum_balance(accounts, "acc4") is True


def test_unknown_account_type_defaults_to_zero_minimum():
    accounts = {
        "acc5": {"type": "unknown_type", "balance": 0}
    }
    assert check_minimum_balance(accounts, "acc5") is True


def test_unknown_account_type_negative_balance():
    accounts = {
        "acc5": {"type": "unknown_type", "balance": -10}
    }
    assert check_minimum_balance(accounts, "acc5") is False
