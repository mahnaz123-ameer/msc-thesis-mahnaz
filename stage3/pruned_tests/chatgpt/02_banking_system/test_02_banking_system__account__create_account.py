from account import create_account
import json
import pytest


def test_create_account_01_normal_example():
    result = create_account(accounts={}, account_id='ACC001', name='Alice')
    assert type(result).__name__ == 'tuple'

def test_create_account_02_none_input_accounts():
    with pytest.raises(TypeError):
        create_account(accounts=None, account_id='ACC001', name='Alice')

def test_create_account_03_unmatched_key_accounts():
    result = create_account(accounts={'__edge__': 1}, account_id='ACC001', name='Alice')
    assert type(result).__name__ == 'tuple'



def test_create_account_06_none_input_account_id():
    result = create_account(accounts={}, account_id=None, name='Alice')
    assert type(result).__name__ == 'tuple'




def test_create_account_10_none_input_name():
    result = create_account(accounts={}, account_id='ACC001', name=None)
    assert type(result).__name__ == 'tuple'
