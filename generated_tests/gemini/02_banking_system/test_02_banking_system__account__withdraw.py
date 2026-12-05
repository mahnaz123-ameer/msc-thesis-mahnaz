import pytest
from account import withdraw


def test_withdraw_success():
    accounts = {
        "acc1": {
            "active": True,
            "frozen": False,
            "balance": 100.0,
            "transactions": []
        }
    }
    success, message = withdraw(accounts, "acc1", 40.0)
    assert success is True
    assert message == "Withdrawn 40.0"
    assert accounts["acc1"]["balance"] == 60.0
    assert accounts["acc1"]["transactions"] == [("withdrawal", 40.0)]


def test_withdraw_account_not_found():
    accounts = {}
    success, message = withdraw(accounts, "nonexistent", 50.0)
    assert success is False
    assert message == "Account not found"


def test_withdraw_account_closed():
    accounts = {
        "acc1": {
            "active": False,
            "frozen": False,
            "balance": 100.0,
            "transactions": []
        }
    }
    success, message = withdraw(accounts, "acc1", 50.0)
    assert success is False
    assert message == "Account is closed"
    assert accounts["acc1"]["balance"] == 100.0


def test_withdraw_account_frozen():
    accounts = {
        "acc1": {
            "active": True,
            "frozen": True,
            "balance": 100.0,
            "transactions": []
        }
    }
    success, message = withdraw(accounts, "acc1", 50.0)
    assert success is False
    assert message == "Account is frozen"
    assert accounts["acc1"]["balance"] == 100.0


@pytest.mark.parametrize("invalid_amount", [0, -10.0])
def test_withdraw_non_positive_amount(invalid_amount):
    accounts = {
        "acc1": {
            "active": True,
            "frozen": False,
            "balance": 100.0,
            "transactions": []
        }
    }
    success, message = withdraw(accounts, "acc1", invalid_amount)
    assert success is False
    assert message == "Withdrawal amount must be positive"
    assert accounts["acc1"]["balance"] == 100.0


def test_withdraw_insufficient_balance():
    accounts = {
        "acc1": {
            "active": True,
            "frozen": False,
            "balance": 30.0,
            "transactions": []
        }
    }
    success, message = withdraw(accounts, "acc1", 50.0)
    assert success is False
    assert message == "Insufficient balance"
    assert accounts["acc1"]["balance"] == 30.0
    assert accounts["acc1"]["transactions"] == []


def test_withdraw_exact_balance():
    accounts = {
        "acc1": {
            "active": True,
            "frozen": False,
            "balance": 50.0,
            "transactions": []
        }
    }
    success, message = withdraw(accounts, "acc1", 50.0)
    assert success is True
    assert message == "Withdrawn 50.0"
    assert accounts["acc1"]["balance"] == 0.0
    assert accounts["acc1"]["transactions"] == [("withdrawal", 50.0)]
