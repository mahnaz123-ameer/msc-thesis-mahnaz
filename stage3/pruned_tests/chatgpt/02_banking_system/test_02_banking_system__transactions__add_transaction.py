from transactions import add_transaction
import json
import pytest



def test_add_transaction_02_empty_history():
    result = add_transaction(history={}, account_id='ACC001', txn_type='standard', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_add_transaction_03_none_input_history():
    with pytest.raises(TypeError):
        add_transaction(history=None, account_id='ACC001', txn_type='standard', amount=1000)

def test_add_transaction_04_unmatched_key_history():
    result = add_transaction(history={'__edge__': 1}, account_id='ACC001', txn_type='standard', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_add_transaction_05_empty_string_account_id():
    result = add_transaction(history={'ACC001': []}, account_id='', txn_type='standard', amount=1000)
    assert type(result).__name__ == 'tuple'


def test_add_transaction_07_none_input_account_id():
    result = add_transaction(history={'ACC001': []}, account_id=None, txn_type='standard', amount=1000)
    assert type(result).__name__ == 'tuple'



