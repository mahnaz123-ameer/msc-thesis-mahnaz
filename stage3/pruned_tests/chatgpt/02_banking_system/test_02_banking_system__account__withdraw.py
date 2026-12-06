from account import withdraw
import json
import pytest


def test_withdraw_01_normal_example():
    result = withdraw(accounts={'ACC001': {'frozen': False, 'balance': 5000, 'active': True, 'transactions': []}}, account_id='ACC001', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_withdraw_02_empty_accounts():
    result = withdraw(accounts={}, account_id='ACC001', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_withdraw_03_none_input_accounts():
    with pytest.raises(TypeError):
        withdraw(accounts=None, account_id='ACC001', amount=1000)

def test_withdraw_04_unmatched_key_accounts():
    result = withdraw(accounts={'__edge__': 1}, account_id='ACC001', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_withdraw_05_empty_string_account_id():
    result = withdraw(accounts={'ACC001': {'frozen': False, 'balance': 5000, 'active': True, 'transactions': []}}, account_id='', amount=1000)
    assert type(result).__name__ == 'tuple'


def test_withdraw_07_none_input_account_id():
    result = withdraw(accounts={'ACC001': {'frozen': False, 'balance': 5000, 'active': True, 'transactions': []}}, account_id=None, amount=1000)
    assert type(result).__name__ == 'tuple'


def test_withdraw_09_zero_amount():
    result = withdraw(accounts={'ACC001': {'frozen': False, 'balance': 5000, 'active': True, 'transactions': []}}, account_id='ACC001', amount=0)
    assert type(result).__name__ == 'tuple'

