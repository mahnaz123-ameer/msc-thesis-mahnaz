import pytest
from account import deposit


def make_accounts():
    return {
        "A1": {"balance": 1000, "active": True, "frozen": False, "transactions": []},
        "A2": {"balance": 500, "active": False, "frozen": False, "transactions": []},
        "A3": {"balance": 200, "active": True, "frozen": True, "transactions": []},
    }


def test_deposit_success():
    accounts = make_accounts()
    assert deposit(accounts, "A1", 250) == (True, "Deposited 250")
    assert accounts["A1"]["balance"] == 1250
    assert accounts["A1"]["transactions"] == [("deposit", 250)]


def test_multiple_deposits_accumulate():
    accounts = make_accounts()
    deposit(accounts, "A1", 100)
    deposit(accounts, "A1", 50)
    assert accounts["A1"]["balance"] == 1150
    assert accounts["A1"]["transactions"] == [("deposit", 100), ("deposit", 50)]


def test_float_deposit():
    accounts = make_accounts()
    assert deposit(accounts, "A1", 0.5) == (True, "Deposited 0.5")
    assert accounts["A1"]["balance"] == pytest.approx(1000.5)


def test_tiny_positive_deposit():
    accounts = make_accounts()
    assert deposit(accounts, "A1", 0.01)[0] is True


def test_zero_deposit_rejected():
    accounts = make_accounts()
    assert deposit(accounts, "A1", 0) == (False, "Deposit amount must be positive")
    assert accounts["A1"]["balance"] == 1000
    assert accounts["A1"]["transactions"] == []


def test_negative_deposit_rejected():
    accounts = make_accounts()
    assert deposit(accounts, "A1", -100) == (False, "Deposit amount must be positive")


def test_unknown_account():
    assert deposit(make_accounts(), "X", 100) == (False, "Account not found")


def test_closed_account():
    accounts = make_accounts()
    assert deposit(accounts, "A2", 100) == (False, "Account is closed")
    assert accounts["A2"]["balance"] == 500


def test_frozen_account():
    accounts = make_accounts()
    assert deposit(accounts, "A3", 100) == (False, "Account is frozen")
    assert accounts["A3"]["balance"] == 200


def test_closed_checked_before_frozen():
    accounts = {"A": {"balance": 0, "active": False, "frozen": True, "transactions": []}}
    assert deposit(accounts, "A", 10) == (False, "Account is closed")


def test_status_checked_before_amount():
    accounts = make_accounts()
    assert deposit(accounts, "A3", -5) == (False, "Account is frozen")


def test_none_amount_raises():
    with pytest.raises(TypeError):
        deposit(make_accounts(), "A1", None)


def test_string_amount_raises():
    with pytest.raises(TypeError):
        deposit(make_accounts(), "A1", "100")
