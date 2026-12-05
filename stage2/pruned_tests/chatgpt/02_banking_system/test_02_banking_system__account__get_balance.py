from account import get_balance
import json
import pytest


def test_get_balance_01_normal_example():
    result = get_balance(accounts={'ACC001': {'balance': 5000, 'active': True}}, account_id='ACC001')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '5000'

def test_get_balance_02_empty_accounts():
    result = get_balance(accounts={}, account_id='ACC001')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_balance_03_none_input_accounts():
    with pytest.raises(TypeError):
        get_balance(accounts=None, account_id='ACC001')

def test_get_balance_04_unmatched_key_accounts():
    result = get_balance(accounts={'__edge__': 1}, account_id='ACC001')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_balance_05_empty_string_account_id():
    result = get_balance(accounts={'ACC001': {'balance': 5000, 'active': True}}, account_id='')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_balance_06_missing_value_account_id():
    result = get_balance(accounts={'ACC001': {'balance': 5000, 'active': True}}, account_id='__missing__')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_balance_07_none_input_account_id():
    result = get_balance(accounts={'ACC001': {'balance': 5000, 'active': True}}, account_id=None)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_balance_08_alternate_value_account_id():
    result = get_balance(accounts={'ACC001': {'balance': 5000, 'active': True}}, account_id='ACC001_edge')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_balance_09_combined_boundary_inputs():
    result = get_balance(accounts={}, account_id='__missing__')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_balance_10_combined_boundary_inputs():
    with pytest.raises(TypeError):
        get_balance(accounts=None, account_id='ACC001_edge')
