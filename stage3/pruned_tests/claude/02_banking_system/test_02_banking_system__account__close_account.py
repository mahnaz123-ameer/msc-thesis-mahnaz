import pytest
from account import close_account


@pytest.fixture
def accounts():
    return {
        "A1": {"balance": 0, "active": True},
        "A2": {"balance": 100, "active": True},
        "A3": {"balance": 0, "active": False},
        "A4": {"balance": -20, "active": True},
    }


def test_close_zero_balance_account(accounts):
    assert close_account(accounts, "A1") == (True, "Account closed")
    assert accounts["A1"]["active"] is False


def test_close_with_positive_balance_rejected(accounts):
    assert close_account(accounts, "A2") == (False, "Please withdraw remaining balance before closing")
    assert accounts["A2"]["active"] is True


def test_close_small_positive_balance_rejected():
    accounts = {"A": {"balance": 0.01, "active": True}}
    assert close_account(accounts, "A")[0] is False


def test_close_negative_balance_allowed(accounts):
    assert close_account(accounts, "A4") == (True, "Account closed")


def test_close_already_closed(accounts):
    assert close_account(accounts, "A3") == (False, "Account already closed")


def test_close_twice(accounts):
    close_account(accounts, "A1")
    assert close_account(accounts, "A1") == (False, "Account already closed")


def test_close_unknown_account(accounts):
    assert close_account(accounts, "X") == (False, "Account not found")


def test_close_empty_accounts():
    assert close_account({}, "A1") == (False, "Account not found")


def test_close_keeps_record(accounts):
    close_account(accounts, "A1")
    assert "A1" in accounts


def test_close_inactive_with_balance_reports_already_closed():
    accounts = {"A": {"balance": 500, "active": False}}
    assert close_account(accounts, "A") == (False, "Account already closed")


def test_close_missing_balance_key_raises():
    with pytest.raises(KeyError):
        close_account({"A": {"active": True}}, "A")


def test_close_none_accounts_raises():
    with pytest.raises(TypeError):
        close_account(None, "A1")
