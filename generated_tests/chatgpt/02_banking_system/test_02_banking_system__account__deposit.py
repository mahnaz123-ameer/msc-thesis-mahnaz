from account import deposit
import json
import pytest


def test_deposit_01_normal_example():
    result = deposit(accounts={'ACC001': {'frozen': False, 'balance': 5000, 'active': True, 'transactions': []}}, account_id='ACC001', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_deposit_02_empty_accounts():
    result = deposit(accounts={}, account_id='ACC001', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_deposit_03_none_input_accounts():
    with pytest.raises(TypeError):
        deposit(accounts=None, account_id='ACC001', amount=1000)

def test_deposit_04_unmatched_key_accounts():
    result = deposit(accounts={'__edge__': 1}, account_id='ACC001', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_deposit_05_empty_string_account_id():
    result = deposit(accounts={'ACC001': {'frozen': False, 'balance': 5000, 'active': True, 'transactions': []}}, account_id='', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_deposit_06_missing_value_account_id():
    result = deposit(accounts={'ACC001': {'frozen': False, 'balance': 5000, 'active': True, 'transactions': []}}, account_id='__missing__', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_deposit_07_none_input_account_id():
    result = deposit(accounts={'ACC001': {'frozen': False, 'balance': 5000, 'active': True, 'transactions': []}}, account_id=None, amount=1000)
    assert type(result).__name__ == 'tuple'

def test_deposit_08_alternate_value_account_id():
    result = deposit(accounts={'ACC001': {'frozen': False, 'balance': 5000, 'active': True, 'transactions': []}}, account_id='ACC001_edge', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_deposit_09_zero_amount():
    result = deposit(accounts={'ACC001': {'frozen': False, 'balance': 5000, 'active': True, 'transactions': []}}, account_id='ACC001', amount=0)
    assert type(result).__name__ == 'tuple'

def test_deposit_10_one_amount():
    result = deposit(accounts={'ACC001': {'frozen': False, 'balance': 5000, 'active': True, 'transactions': []}}, account_id='ACC001', amount=1)
    assert type(result).__name__ == 'tuple'
