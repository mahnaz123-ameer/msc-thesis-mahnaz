import pytest
from account import unfreeze_account


@pytest.fixture
def accounts():
    return {
        "A1": {"balance": 100, "active": True, "frozen": True},
        "A2": {"balance": 50, "active": True, "frozen": False},
    }


def test_unfreeze_frozen_account(accounts):
    assert unfreeze_account(accounts, "A1") == (True, "Account unfrozen")
    assert accounts["A1"]["frozen"] is False


def test_unfreeze_not_frozen(accounts):
    assert unfreeze_account(accounts, "A2") == (False, "Account is not frozen")
    assert accounts["A2"]["frozen"] is False


def test_unfreeze_twice(accounts):
    unfreeze_account(accounts, "A1")
    assert unfreeze_account(accounts, "A1") == (False, "Account is not frozen")


def test_unfreeze_does_not_change_other_fields(accounts):
    unfreeze_account(accounts, "A1")
    assert accounts["A1"]["balance"] == 100
    assert accounts["A1"]["active"] is True


def test_unfreeze_inactive_frozen_account_allowed():
    accounts = {"A": {"active": False, "frozen": True}}
    assert unfreeze_account(accounts, "A") == (True, "Account unfrozen")


def test_unfreeze_unknown_account(accounts):
    assert unfreeze_account(accounts, "X") == (False, "Account not found")


def test_unfreeze_empty_accounts():
    assert unfreeze_account({}, "A1") == (False, "Account not found")


def test_unfreeze_missing_frozen_key_raises():
    with pytest.raises(KeyError):
        unfreeze_account({"A": {"active": True}}, "A")


def test_unfreeze_none_accounts_raises():
    with pytest.raises(TypeError):
        unfreeze_account(None, "A1")
