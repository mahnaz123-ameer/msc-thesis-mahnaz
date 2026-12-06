import pytest
from fraud import lock_account_after_failed_attempts


@pytest.fixture
def accounts():
    return {"A1": {"balance": 100, "frozen": False}}


def test_locks_at_max_attempts(accounts):
    assert lock_account_after_failed_attempts(accounts, "A1", 3) == (
        True, "Account locked due to multiple failed attempts")
    assert accounts["A1"]["frozen"] is True


def test_locks_above_max_attempts(accounts):
    assert lock_account_after_failed_attempts(accounts, "A1", 10)[0] is True
    assert accounts["A1"]["frozen"] is True


def test_one_below_max(accounts):
    assert lock_account_after_failed_attempts(accounts, "A1", 2) == (False, "1 attempts remaining")
    assert accounts["A1"]["frozen"] is False


def test_zero_failed_attempts(accounts):
    assert lock_account_after_failed_attempts(accounts, "A1", 0) == (False, "3 attempts remaining")


def test_custom_max_attempts(accounts):
    assert lock_account_after_failed_attempts(accounts, "A1", 4, max_attempts=5) == (False, "1 attempts remaining")
    assert lock_account_after_failed_attempts(accounts, "A1", 5, max_attempts=5)[0] is True


def test_max_attempts_zero_locks_immediately(accounts):
    assert lock_account_after_failed_attempts(accounts, "A1", 0, max_attempts=0)[0] is True


def test_negative_failed_attempts(accounts):
    assert lock_account_after_failed_attempts(accounts, "A1", -1) == (False, "4 attempts remaining")
    assert accounts["A1"]["frozen"] is False


def test_already_frozen_account_still_reports_locked():
    accounts = {"A1": {"frozen": True}}
    assert lock_account_after_failed_attempts(accounts, "A1", 3)[0] is True
    assert accounts["A1"]["frozen"] is True


def test_lock_adds_frozen_key_if_missing():
    accounts = {"A1": {}}
    lock_account_after_failed_attempts(accounts, "A1", 3)
    assert accounts["A1"]["frozen"] is True


def test_unknown_account(accounts):
    assert lock_account_after_failed_attempts(accounts, "X", 5) == (False, "Account not found")


def test_none_attempts_raises(accounts):
    with pytest.raises(TypeError):
        lock_account_after_failed_attempts(accounts, "A1", None)
