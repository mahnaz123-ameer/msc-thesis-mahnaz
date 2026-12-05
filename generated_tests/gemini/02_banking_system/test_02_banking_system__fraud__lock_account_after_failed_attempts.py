import pytest
from fraud import lock_account_after_failed_attempts


def test_account_not_found():
    accounts = {"123": {"frozen": False}}
    success, message = lock_account_after_failed_attempts(accounts, "999", 2)
    assert success is False
    assert message == "Account not found"


def test_attempts_below_max():
    accounts = {"123": {"frozen": False}}
    success, message = lock_account_after_failed_attempts(accounts, "123", 1, max_attempts=3)
    assert success is False
    assert message == "2 attempts remaining"
    assert accounts["123"]["frozen"] is False


def test_attempts_equal_to_max():
    accounts = {"123": {"frozen": False}}
    success, message = lock_account_after_failed_attempts(accounts, "123", 3, max_attempts=3)
    assert success is True
    assert message == "Account locked due to multiple failed attempts"
    assert accounts["123"]["frozen"] is True


def test_attempts_exceed_max():
    accounts = {"123": {"frozen": False}}
    success, message = lock_account_after_failed_attempts(accounts, "123", 5, max_attempts=3)
    assert success is True
    assert message == "Account locked due to multiple failed attempts"
    assert accounts["123"]["frozen"] is True


def test_custom_max_attempts():
    accounts = {"456": {"frozen": False}}
    
    # Below custom max
    success, message = lock_account_after_failed_attempts(accounts, "456", 2, max_attempts=5)
    assert success is False
    assert message == "3 attempts remaining"
    assert accounts["456"]["frozen"] is False

    # Equal to custom max
    success, message = lock_account_after_failed_attempts(accounts, "456", 5, max_attempts=5)
    assert success is True
    assert message == "Account locked due to multiple failed attempts"
    assert accounts["456"]["frozen"] is True
