import pytest

from account import is_account_active


@pytest.fixture
def accounts():
    return {
        "ACC001": {"active": True},
        "ACC002": {"active": False},
    }


def test_active_account_returns_true(accounts):
    assert is_account_active(accounts, "ACC001") is True


def test_inactive_account_returns_false(accounts):
    assert is_account_active(accounts, "ACC002") is False


def test_missing_account_returns_false(accounts):
    assert is_account_active(accounts, "ACC999") is False


def test_empty_accounts_returns_false():
    assert is_account_active({}, "ACC001") is False


def test_account_id_case_sensitive(accounts):
    assert is_account_active(accounts, "acc001") is False


def test_none_account_id_returns_false(accounts):
    assert is_account_active(accounts, None) is False


def test_returns_raw_stored_value():
    accounts = {"A": {"active": "yes"}}
    assert is_account_active(accounts, "A") == "yes"


def test_integer_account_ids():
    accounts = {1: {"active": True}}
    assert is_account_active(accounts, 1) is True
    assert is_account_active(accounts, "1") is False


def test_does_not_modify_accounts(accounts):
    snapshot = {k: dict(v) for k, v in accounts.items()}
    is_account_active(accounts, "ACC001")
    is_account_active(accounts, "missing")
    assert accounts == snapshot


def test_missing_active_key_raises_key_error():
    with pytest.raises(KeyError):
        is_account_active({"A": {"balance": 10}}, "A")


def test_accounts_none_raises_type_error():
    with pytest.raises(TypeError):
        is_account_active(None, "A")


def test_unhashable_account_id_raises_type_error(accounts):
    with pytest.raises(TypeError):
        is_account_active(accounts, ["ACC001"])
