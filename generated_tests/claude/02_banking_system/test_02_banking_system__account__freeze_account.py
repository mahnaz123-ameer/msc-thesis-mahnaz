import pytest
from account import freeze_account


@pytest.fixture
def accounts():
    return {
        "A1": {"balance": 100, "active": True, "frozen": False},
        "A2": {"balance": 50, "active": True, "frozen": True},
    }


def test_freeze_with_default_reason(accounts):
    assert freeze_account(accounts, "A1") == (True, "Account frozen: Suspicious activity")
    assert accounts["A1"]["frozen"] is True


def test_freeze_with_custom_reason(accounts):
    assert freeze_account(accounts, "A1", "Court order") == (True, "Account frozen: Court order")


def test_freeze_with_empty_reason(accounts):
    assert freeze_account(accounts, "A1", "") == (True, "Account frozen: ")


def test_freeze_does_not_change_other_fields(accounts):
    freeze_account(accounts, "A1")
    assert accounts["A1"]["balance"] == 100
    assert accounts["A1"]["active"] is True


def test_freeze_already_frozen(accounts):
    assert freeze_account(accounts, "A2") == (False, "Account already frozen")
    assert accounts["A2"]["frozen"] is True


def test_freeze_twice(accounts):
    freeze_account(accounts, "A1")
    assert freeze_account(accounts, "A1") == (False, "Account already frozen")


def test_freeze_inactive_account_allowed():
    accounts = {"A": {"active": False, "frozen": False}}
    assert freeze_account(accounts, "A")[0] is True


def test_freeze_unknown_account(accounts):
    assert freeze_account(accounts, "X") == (False, "Account not found")


def test_freeze_empty_accounts():
    assert freeze_account({}, "A1") == (False, "Account not found")


def test_freeze_missing_frozen_key_raises():
    with pytest.raises(KeyError):
        freeze_account({"A": {"active": True}}, "A")


def test_freeze_none_accounts_raises():
    with pytest.raises(TypeError):
        freeze_account(None, "A1")
