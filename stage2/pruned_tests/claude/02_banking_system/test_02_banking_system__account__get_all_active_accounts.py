import pytest
from account import get_all_active_accounts


@pytest.fixture
def accounts():
    return {
        "A1": {"name": "Alice", "balance": 100, "active": True},
        "A2": {"name": "Bob", "balance": 0, "active": False},
        "A3": {"name": "Carol", "balance": 50, "active": True},
    }


def test_returns_active_accounts(accounts):
    result = get_all_active_accounts(accounts)
    assert set(result) == {"A1", "A3"}
    assert result["A1"] is accounts["A1"]


def test_all_inactive_returns_empty():
    assert get_all_active_accounts({"A": {"active": False}}) == {}


def test_all_active_returns_all():
    a = {"A": {"active": True}, "B": {"active": True}}
    assert get_all_active_accounts(a) == a


def test_empty_input():
    assert get_all_active_accounts({}) == {}


def test_frozen_but_active_is_included():
    a = {"A": {"active": True, "frozen": True}}
    assert get_all_active_accounts(a) == a


def test_returns_new_dict_without_mutation(accounts):
    before = {k: dict(v) for k, v in accounts.items()}
    result = get_all_active_accounts(accounts)
    assert result is not accounts
    assert accounts == before


def test_missing_active_key_raises():
    with pytest.raises(KeyError):
        get_all_active_accounts({"A": {"balance": 1}})


def test_none_input_raises():
    with pytest.raises(AttributeError):
        get_all_active_accounts(None)
