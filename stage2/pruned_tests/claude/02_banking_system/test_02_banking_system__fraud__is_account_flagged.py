import pytest

from fraud import is_account_flagged


@pytest.fixture
def accounts():
    return {
        "ACC001": {"flagged": True},
        "ACC002": {"flagged": False},
        "ACC003": {"balance": 100},
    }


def test_flagged_account_true(accounts):
    assert is_account_flagged(accounts, "ACC001") is True


def test_unflagged_account_false(accounts):
    assert is_account_flagged(accounts, "ACC002") is False


def test_account_without_flag_key_defaults_false(accounts):
    assert is_account_flagged(accounts, "ACC003") is False


def test_missing_account_false(accounts):
    assert is_account_flagged(accounts, "NOPE") is False


def test_empty_accounts_false():
    assert is_account_flagged({}, "ACC001") is False


def test_none_account_id_false(accounts):
    assert is_account_flagged(accounts, None) is False


def test_returns_raw_value():
    assert is_account_flagged({"A": {"flagged": "yes"}}, "A") == "yes"


def test_does_not_add_flag_key(accounts):
    is_account_flagged(accounts, "ACC003")
    assert "flagged" not in accounts["ACC003"]


def test_accounts_none_raises_type_error():
    with pytest.raises(TypeError):
        is_account_flagged(None, "A")


def test_account_value_not_dict_raises_attribute_error():
    with pytest.raises(AttributeError):
        is_account_flagged({"A": ["flagged"]}, "A")
