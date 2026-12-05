from transactions import reverse_transaction
import json
import pytest


def test_reverse_transaction_01_normal_example():
    result = reverse_transaction(history={'ACC001': {'10': {'type': 'debit', 'amount': 1000}}}, account_id='ACC001', txn_index=10)
    assert type(result).__name__ == 'tuple'

def test_reverse_transaction_02_empty_history():
    result = reverse_transaction(history={}, account_id='ACC001', txn_index=10)
    assert type(result).__name__ == 'tuple'

def test_reverse_transaction_03_none_input_history():
    with pytest.raises(AttributeError):
        reverse_transaction(history=None, account_id='ACC001', txn_index=10)

def test_reverse_transaction_04_unmatched_key_history():
    result = reverse_transaction(history={'__edge__': 1}, account_id='ACC001', txn_index=10)
    assert type(result).__name__ == 'tuple'

def test_reverse_transaction_05_empty_string_account_id():
    result = reverse_transaction(history={'ACC001': {'10': {'type': 'debit', 'amount': 1000}}}, account_id='', txn_index=10)
    assert type(result).__name__ == 'tuple'

def test_reverse_transaction_06_missing_value_account_id():
    result = reverse_transaction(history={'ACC001': {'10': {'type': 'debit', 'amount': 1000}}}, account_id='__missing__', txn_index=10)
    assert type(result).__name__ == 'tuple'

def test_reverse_transaction_07_none_input_account_id():
    result = reverse_transaction(history={'ACC001': {'10': {'type': 'debit', 'amount': 1000}}}, account_id=None, txn_index=10)
    assert type(result).__name__ == 'tuple'

def test_reverse_transaction_08_alternate_value_account_id():
    result = reverse_transaction(history={'ACC001': {'10': {'type': 'debit', 'amount': 1000}}}, account_id='ACC001_edge', txn_index=10)
    assert type(result).__name__ == 'tuple'

def test_reverse_transaction_09_zero_txn_index():
    with pytest.raises(KeyError):
        reverse_transaction(history={'ACC001': {'10': {'type': 'debit', 'amount': 1000}}}, account_id='ACC001', txn_index=0)

def test_reverse_transaction_10_one_txn_index():
    result = reverse_transaction(history={'ACC001': {'10': {'type': 'debit', 'amount': 1000}}}, account_id='ACC001', txn_index=1)
    assert type(result).__name__ == 'tuple'
