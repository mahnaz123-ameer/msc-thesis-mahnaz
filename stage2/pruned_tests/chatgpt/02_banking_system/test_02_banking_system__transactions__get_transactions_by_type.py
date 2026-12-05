from transactions import get_transactions_by_type
import json
import pytest


def test_get_transactions_by_type_01_normal_example():
    result = get_transactions_by_type(history={'ACC001': [{'type': 'standard'}]}, account_id='ACC001', txn_type='standard')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[{"type": "standard"}]'

def test_get_transactions_by_type_02_empty_history():
    result = get_transactions_by_type(history={}, account_id='ACC001', txn_type='standard')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_transactions_by_type_03_none_input_history():
    with pytest.raises(AttributeError):
        get_transactions_by_type(history=None, account_id='ACC001', txn_type='standard')

def test_get_transactions_by_type_04_unmatched_key_history():
    result = get_transactions_by_type(history={'__edge__': 1}, account_id='ACC001', txn_type='standard')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_transactions_by_type_05_empty_string_account_id():
    result = get_transactions_by_type(history={'ACC001': [{'type': 'standard'}]}, account_id='', txn_type='standard')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_transactions_by_type_06_missing_value_account_id():
    result = get_transactions_by_type(history={'ACC001': [{'type': 'standard'}]}, account_id='__missing__', txn_type='standard')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_transactions_by_type_07_none_input_account_id():
    result = get_transactions_by_type(history={'ACC001': [{'type': 'standard'}]}, account_id=None, txn_type='standard')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_transactions_by_type_08_alternate_value_account_id():
    result = get_transactions_by_type(history={'ACC001': [{'type': 'standard'}]}, account_id='ACC001_edge', txn_type='standard')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_transactions_by_type_09_empty_string_txn_type():
    result = get_transactions_by_type(history={'ACC001': [{'type': 'standard'}]}, account_id='ACC001', txn_type='')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_transactions_by_type_10_missing_value_txn_type():
    result = get_transactions_by_type(history={'ACC001': [{'type': 'standard'}]}, account_id='ACC001', txn_type='__missing__')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'
