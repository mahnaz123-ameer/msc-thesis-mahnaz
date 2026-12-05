from account import unfreeze_account
import json
import pytest


def test_unfreeze_account_01_normal_example():
    result = unfreeze_account(accounts={'ACC001': {'frozen': True}}, account_id='ACC001')
    assert type(result).__name__ == 'tuple'

def test_unfreeze_account_02_empty_accounts():
    result = unfreeze_account(accounts={}, account_id='ACC001')
    assert type(result).__name__ == 'tuple'

def test_unfreeze_account_03_none_input_accounts():
    with pytest.raises(TypeError):
        unfreeze_account(accounts=None, account_id='ACC001')

def test_unfreeze_account_04_unmatched_key_accounts():
    result = unfreeze_account(accounts={'__edge__': 1}, account_id='ACC001')
    assert type(result).__name__ == 'tuple'

def test_unfreeze_account_05_empty_string_account_id():
    result = unfreeze_account(accounts={'ACC001': {'frozen': True}}, account_id='')
    assert type(result).__name__ == 'tuple'

def test_unfreeze_account_06_missing_value_account_id():
    result = unfreeze_account(accounts={'ACC001': {'frozen': True}}, account_id='__missing__')
    assert type(result).__name__ == 'tuple'

def test_unfreeze_account_07_none_input_account_id():
    result = unfreeze_account(accounts={'ACC001': {'frozen': True}}, account_id=None)
    assert type(result).__name__ == 'tuple'

def test_unfreeze_account_08_alternate_value_account_id():
    result = unfreeze_account(accounts={'ACC001': {'frozen': True}}, account_id='ACC001_edge')
    assert type(result).__name__ == 'tuple'

def test_unfreeze_account_09_combined_boundary_inputs():
    result = unfreeze_account(accounts={}, account_id='__missing__')
    assert type(result).__name__ == 'tuple'

def test_unfreeze_account_10_combined_boundary_inputs():
    with pytest.raises(TypeError):
        unfreeze_account(accounts=None, account_id='ACC001_edge')
