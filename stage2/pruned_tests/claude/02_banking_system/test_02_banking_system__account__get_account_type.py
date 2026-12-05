import pytest

from account import get_account_type


@pytest.fixture
def accounts():
    return {
        "ACC001": {"type": "savings", "balance": 1000},
        "ACC002": {"type": "current", "balance": 500},
        "ACC003": {"type": "fixed_deposit", "balance": 0},
    }


def test_returns_savings_type(accounts):
    assert get_account_type(accounts, "ACC001") == "savings"


def test_returns_current_type(accounts):
    assert get_account_type(accounts, "ACC002") == "current"


def test_returns_fixed_deposit_type(accounts):
    assert get_account_type(accounts, "ACC003") == "fixed_deposit"


def test_missing_account_returns_none(accounts):
    assert get_account_type(accounts, "ACC999") is None


def test_empty_accounts_returns_none():
    assert get_account_type({}, "ACC001") is None


def test_account_id_is_case_sensitive(accounts):
    assert get_account_type(accounts, "acc001") is None


def test_none_account_id_returns_none(accounts):
    assert get_account_type(accounts, None) is None


def test_integer_account_id():
    accounts = {101: {"type": "savings"}}
    assert get_account_type(accounts, 101) == "savings"
    assert get_account_type(accounts, "101") is None


def test_empty_string_type_returned_as_is():
    accounts = {"A": {"type": ""}}
    assert get_account_type(accounts, "A") == ""


def test_none_type_value_returned():
    accounts = {"A": {"type": None}}
    assert get_account_type(accounts, "A") is None


def test_does_not_modify_accounts(accounts):
    snapshot = {k: dict(v) for k, v in accounts.items()}
    get_account_type(accounts, "ACC001")
    get_account_type(accounts, "missing")
    assert accounts == snapshot


def test_missing_type_key_raises_key_error():
    accounts = {"A": {"balance": 100}}
    with pytest.raises(KeyError):
        get_account_type(accounts, "A")


def test_accounts_none_raises_type_error():
    with pytest.raises(TypeError):
        get_account_type(None, "ACC001")


def test_unhashable_account_id_raises_type_error(accounts):
    with pytest.raises(TypeError):
        get_account_type(accounts, ["ACC001"])
