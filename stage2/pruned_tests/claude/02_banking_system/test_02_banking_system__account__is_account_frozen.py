import pytest

from account import is_account_frozen


@pytest.fixture
def accounts():
    return {
        "ACC001": {"frozen": True},
        "ACC002": {"frozen": False},
    }


def test_frozen_account_returns_true(accounts):
    assert is_account_frozen(accounts, "ACC001") is True


def test_unfrozen_account_returns_false(accounts):
    assert is_account_frozen(accounts, "ACC002") is False


def test_missing_account_returns_false(accounts):
    assert is_account_frozen(accounts, "NOPE") is False


def test_empty_accounts_returns_false():
    assert is_account_frozen({}, "ACC001") is False


def test_account_id_case_sensitive(accounts):
    assert is_account_frozen(accounts, "acc001") is False


def test_none_account_id_returns_false(accounts):
    assert is_account_frozen(accounts, None) is False


def test_returns_raw_stored_value():
    assert is_account_frozen({"A": {"frozen": 1}}, "A") == 1


def test_does_not_modify_accounts(accounts):
    snapshot = {k: dict(v) for k, v in accounts.items()}
    is_account_frozen(accounts, "ACC001")
    assert accounts == snapshot


def test_missing_frozen_key_raises_key_error():
    with pytest.raises(KeyError):
        is_account_frozen({"A": {"active": True}}, "A")


def test_accounts_none_raises_type_error():
    with pytest.raises(TypeError):
        is_account_frozen(None, "A")


def test_unhashable_account_id_raises_type_error(accounts):
    with pytest.raises(TypeError):
        is_account_frozen(accounts, {"id": "ACC001"})
