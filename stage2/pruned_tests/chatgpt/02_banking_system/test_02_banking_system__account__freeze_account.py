from account import freeze_account
import json
import pytest


def test_freeze_account_01_normal_example():
    result = freeze_account(accounts={'ACC001': {'frozen': False}}, account_id='ACC001')
    assert type(result).__name__ == 'tuple'

def test_freeze_account_02_empty_accounts():
    result = freeze_account(accounts={}, account_id='ACC001')
    assert type(result).__name__ == 'tuple'

def test_freeze_account_03_none_input_accounts():
    with pytest.raises(TypeError):
        freeze_account(accounts=None, account_id='ACC001')

def test_freeze_account_04_unmatched_key_accounts():
    result = freeze_account(accounts={'__edge__': 1}, account_id='ACC001')
    assert type(result).__name__ == 'tuple'

def test_freeze_account_05_empty_string_account_id():
    result = freeze_account(accounts={'ACC001': {'frozen': False}}, account_id='')
    assert type(result).__name__ == 'tuple'

def test_freeze_account_06_missing_value_account_id():
    result = freeze_account(accounts={'ACC001': {'frozen': False}}, account_id='__missing__')
    assert type(result).__name__ == 'tuple'

def test_freeze_account_07_none_input_account_id():
    result = freeze_account(accounts={'ACC001': {'frozen': False}}, account_id=None)
    assert type(result).__name__ == 'tuple'

def test_freeze_account_08_alternate_value_account_id():
    result = freeze_account(accounts={'ACC001': {'frozen': False}}, account_id='ACC001_edge')
    assert type(result).__name__ == 'tuple'

def test_freeze_account_09_reason():
    result = freeze_account(accounts={'ACC001': {'frozen': False}}, account_id='ACC001', reason='Requested by user')
    assert type(result).__name__ == 'tuple'

def test_freeze_account_10_empty_string_reason():
    result = freeze_account(accounts={'ACC001': {'frozen': False}}, account_id='ACC001', reason='')
    assert type(result).__name__ == 'tuple'
