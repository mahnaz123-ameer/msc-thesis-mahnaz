import pytest

from fraud import flag_account


@pytest.fixture
def accounts():
    return {
        "ACC001": {"balance": 1000},
        "ACC002": {"balance": 50, "flagged": True, "flag_reason": "old reason"},
    }


def test_flag_existing_account_returns_success(accounts):
    ok, msg = flag_account(accounts, "ACC001", "Suspicious activity")
    assert ok is True
    assert msg == "Account flagged: Suspicious activity"


def test_flag_sets_flagged_and_reason(accounts):
    flag_account(accounts, "ACC001", "Large transfer")
    assert accounts["ACC001"]["flagged"] is True
    assert accounts["ACC001"]["flag_reason"] == "Large transfer"


def test_flag_preserves_other_fields(accounts):
    flag_account(accounts, "ACC001", "x")
    assert accounts["ACC001"]["balance"] == 1000


def test_reflag_overwrites_reason(accounts):
    ok, msg = flag_account(accounts, "ACC002", "new reason")
    assert ok is True
    assert accounts["ACC002"]["flag_reason"] == "new reason"
    assert msg == "Account flagged: new reason"


def test_flag_does_not_affect_other_accounts(accounts):
    flag_account(accounts, "ACC001", "x")
    assert accounts["ACC002"]["flag_reason"] == "old reason"


def test_empty_reason(accounts):
    ok, msg = flag_account(accounts, "ACC001", "")
    assert ok is True
    assert msg == "Account flagged: "
    assert accounts["ACC001"]["flag_reason"] == ""


def test_none_reason(accounts):
    ok, msg = flag_account(accounts, "ACC001", None)
    assert ok is True
    assert msg == "Account flagged: None"
    assert accounts["ACC001"]["flag_reason"] is None


def test_missing_account_returns_failure(accounts):
    assert flag_account(accounts, "ACC999", "x") == (False, "Account not found")


def test_missing_account_does_not_add_entry(accounts):
    flag_account(accounts, "ACC999", "x")
    assert "ACC999" not in accounts


def test_empty_accounts():
    assert flag_account({}, "ACC001", "x") == (False, "Account not found")


def test_accounts_none_raises_type_error():
    with pytest.raises(TypeError):
        flag_account(None, "ACC001", "x")


def test_account_value_not_dict_raises_type_error():
    with pytest.raises(TypeError):
        flag_account({"A": "not a dict"}, "A", "x")
