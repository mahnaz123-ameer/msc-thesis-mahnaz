import pytest

from fraud import unflag_account


@pytest.fixture
def accounts():
    return {
        "ACC001": {"balance": 100, "flagged": True, "flag_reason": "fraud"},
        "ACC002": {"balance": 200},
    }


def test_unflag_existing_account_returns_success(accounts):
    assert unflag_account(accounts, "ACC001") == (True, "Account unflagged")


def test_unflag_sets_flagged_false(accounts):
    unflag_account(accounts, "ACC001")
    assert accounts["ACC001"]["flagged"] is False


def test_unflag_removes_reason(accounts):
    unflag_account(accounts, "ACC001")
    assert "flag_reason" not in accounts["ACC001"]


def test_unflag_preserves_other_fields(accounts):
    unflag_account(accounts, "ACC001")
    assert accounts["ACC001"]["balance"] == 100


def test_unflag_account_never_flagged(accounts):
    ok, msg = unflag_account(accounts, "ACC002")
    assert ok is True
    assert msg == "Account unflagged"
    assert accounts["ACC002"]["flagged"] is False
    assert "flag_reason" not in accounts["ACC002"]


def test_unflag_twice_is_idempotent(accounts):
    unflag_account(accounts, "ACC001")
    assert unflag_account(accounts, "ACC001") == (True, "Account unflagged")
    assert accounts["ACC001"] == {"balance": 100, "flagged": False}


def test_missing_account_returns_failure(accounts):
    assert unflag_account(accounts, "ACC999") == (False, "Account not found")


def test_missing_account_does_not_add_entry(accounts):
    unflag_account(accounts, "ACC999")
    assert "ACC999" not in accounts


def test_empty_accounts():
    assert unflag_account({}, "A") == (False, "Account not found")


def test_accounts_none_raises_type_error():
    with pytest.raises(TypeError):
        unflag_account(None, "A")


def test_account_value_not_dict_raises_type_error():
    with pytest.raises(TypeError):
        unflag_account({"A": "x"}, "A")
