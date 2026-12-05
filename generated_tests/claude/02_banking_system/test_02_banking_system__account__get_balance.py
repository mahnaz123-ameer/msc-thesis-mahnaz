import pytest
from account import get_balance


@pytest.fixture
def accounts():
    return {
        "A1": {"balance": 1500, "active": True},
        "A2": {"balance": 300, "active": False},
        "A3": {"balance": 0, "active": True},
        "A4": {"balance": 99.99, "active": True},
    }


def test_balance_of_active_account(accounts):
    assert get_balance(accounts, "A1") == 1500


def test_zero_balance(accounts):
    assert get_balance(accounts, "A3") == 0


def test_float_balance(accounts):
    assert get_balance(accounts, "A4") == 99.99


def test_frozen_active_account_still_returns_balance():
    assert get_balance({"A": {"balance": 10, "active": True, "frozen": True}}, "A") == 10


def test_inactive_account_returns_none(accounts):
    assert get_balance(accounts, "A2") is None


def test_unknown_account_returns_none(accounts):
    assert get_balance(accounts, "X") is None


def test_empty_accounts_returns_none():
    assert get_balance({}, "A1") is None


def test_none_id_returns_none(accounts):
    assert get_balance(accounts, None) is None


def test_does_not_mutate(accounts):
    get_balance(accounts, "A1")
    assert accounts["A1"] == {"balance": 1500, "active": True}


def test_missing_balance_key_raises():
    with pytest.raises(KeyError):
        get_balance({"A": {"active": True}}, "A")


def test_none_accounts_raises():
    with pytest.raises(TypeError):
        get_balance(None, "A1")
