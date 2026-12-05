from account import is_account_active
import pytest


def test_account_active_true():
    accounts = {"ACC001": {"active": True}, "ACC002": {"active": False}}
    assert is_account_active(accounts, "ACC001") is True


def test_account_active_false():
    accounts = {"ACC001": {"active": True}, "ACC002": {"active": False}}
    assert is_account_active(accounts, "ACC002") is False


def test_account_not_found():
    accounts = {"ACC001": {"active": True}}
    assert is_account_active(accounts, "ACC999") is False


def test_empty_accounts_dictionary():
    accounts = {}
    assert is_account_active(accounts, "ACC001") is False


def test_none_account_id():
    accounts = {None: {"active": True}}
    assert is_account_active(accounts, None) is True


def test_account_id_not_hashable():
    accounts = {"ACC001": {"active": True}}
    # Passing a list (unhashable type) as account_id should return False safely instead of raising TypeError
    assert is_account_active(accounts, ["ACC001"]) is False
