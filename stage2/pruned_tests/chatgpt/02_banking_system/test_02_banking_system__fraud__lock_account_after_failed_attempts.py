from fraud import lock_account_after_failed_attempts
import json
import pytest


def test_lock_account_after_failed_attempts_01_normal_example():
    result = lock_account_after_failed_attempts(accounts={'ACC001': {'frozen': 'sample'}}, account_id='ACC001', failed_attempts=3)
    assert type(result).__name__ == 'tuple'

def test_lock_account_after_failed_attempts_02_empty_accounts():
    result = lock_account_after_failed_attempts(accounts={}, account_id='ACC001', failed_attempts=3)
    assert type(result).__name__ == 'tuple'

def test_lock_account_after_failed_attempts_03_none_input_accounts():
    with pytest.raises(TypeError):
        lock_account_after_failed_attempts(accounts=None, account_id='ACC001', failed_attempts=3)

def test_lock_account_after_failed_attempts_04_unmatched_key_accounts():
    result = lock_account_after_failed_attempts(accounts={'__edge__': 1}, account_id='ACC001', failed_attempts=3)
    assert type(result).__name__ == 'tuple'

def test_lock_account_after_failed_attempts_05_empty_string_account_id():
    result = lock_account_after_failed_attempts(accounts={'ACC001': {'frozen': 'sample'}}, account_id='', failed_attempts=3)
    assert type(result).__name__ == 'tuple'

def test_lock_account_after_failed_attempts_06_missing_value_account_id():
    result = lock_account_after_failed_attempts(accounts={'ACC001': {'frozen': 'sample'}}, account_id='__missing__', failed_attempts=3)
    assert type(result).__name__ == 'tuple'

def test_lock_account_after_failed_attempts_07_none_input_account_id():
    result = lock_account_after_failed_attempts(accounts={'ACC001': {'frozen': 'sample'}}, account_id=None, failed_attempts=3)
    assert type(result).__name__ == 'tuple'

def test_lock_account_after_failed_attempts_08_alternate_value_account_id():
    result = lock_account_after_failed_attempts(accounts={'ACC001': {'frozen': 'sample'}}, account_id='ACC001_edge', failed_attempts=3)
    assert type(result).__name__ == 'tuple'

def test_lock_account_after_failed_attempts_09_zero_failed_attempts():
    result = lock_account_after_failed_attempts(accounts={'ACC001': {'frozen': 'sample'}}, account_id='ACC001', failed_attempts=0)
    assert type(result).__name__ == 'tuple'

def test_lock_account_after_failed_attempts_10_one_failed_attempts():
    result = lock_account_after_failed_attempts(accounts={'ACC001': {'frozen': 'sample'}}, account_id='ACC001', failed_attempts=1)
    assert type(result).__name__ == 'tuple'
