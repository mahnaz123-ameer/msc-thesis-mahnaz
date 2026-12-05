import pytest
from account import withdraw


def make_accounts():
    return {
        "A1": {"balance": 1000, "active": True, "frozen": False, "transactions": []},
        "A2": {"balance": 1000, "active": False, "frozen": False, "transactions": []},
        "A3": {"balance": 1000, "active": True, "frozen": True, "transactions": []},
    }


def test_withdraw_success():
    accounts = make_accounts()
    assert withdraw(accounts, "A1", 300) == (True, "Withdrawn 300")
    assert accounts["A1"]["balance"] == 700
    assert accounts["A1"]["transactions"] == [("withdrawal", 300)]


def test_withdraw_entire_balance():
    accounts = make_accounts()
    assert withdraw(accounts, "A1", 1000) == (True, "Withdrawn 1000")
    assert accounts["A1"]["balance"] == 0


def test_withdraw_more_than_balance():
    accounts = make_accounts()
    assert withdraw(accounts, "A1", 1000.01) == (False, "Insufficient balance")
    assert accounts["A1"]["balance"] == 1000
    assert accounts["A1"]["transactions"] == []


def test_multiple_withdrawals():
    accounts = make_accounts()
    withdraw(accounts, "A1", 100)
    withdraw(accounts, "A1", 200)
    assert accounts["A1"]["balance"] == 700
    assert len(accounts["A1"]["transactions"]) == 2


def test_zero_withdrawal_rejected():
    assert withdraw(make_accounts(), "A1", 0) == (False, "Withdrawal amount must be positive")


def test_negative_withdrawal_rejected():
    accounts = make_accounts()
    assert withdraw(accounts, "A1", -50) == (False, "Withdrawal amount must be positive")
    assert accounts["A1"]["balance"] == 1000


def test_unknown_account():
    assert withdraw(make_accounts(), "X", 10) == (False, "Account not found")


def test_closed_account():
    assert withdraw(make_accounts(), "A2", 10) == (False, "Account is closed")


def test_frozen_account():
    accounts = make_accounts()
    assert withdraw(accounts, "A3", 10) == (False, "Account is frozen")
    assert accounts["A3"]["balance"] == 1000


def test_amount_checked_before_balance():
    accounts = {"A": {"balance": 0, "active": True, "frozen": False, "transactions": []}}
    assert withdraw(accounts, "A", -1) == (False, "Withdrawal amount must be positive")


def test_withdraw_from_zero_balance():
    accounts = {"A": {"balance": 0, "active": True, "frozen": False, "transactions": []}}
    assert withdraw(accounts, "A", 1) == (False, "Insufficient balance")


def test_none_amount_raises():
    with pytest.raises(TypeError):
        withdraw(make_accounts(), "A1", None)
