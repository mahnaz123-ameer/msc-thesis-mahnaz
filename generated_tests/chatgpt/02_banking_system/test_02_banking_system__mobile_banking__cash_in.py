from mobile_banking import cash_in
import json
import pytest


def test_cash_in_01_normal_example():
    result = cash_in(wallets={'WAL001': {'balance': 5000}}, wallet_id='WAL001', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_cash_in_02_empty_wallets():
    result = cash_in(wallets={}, wallet_id='WAL001', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_cash_in_03_none_input_wallets():
    with pytest.raises(TypeError):
        cash_in(wallets=None, wallet_id='WAL001', amount=1000)

def test_cash_in_04_unmatched_key_wallets():
    result = cash_in(wallets={'__edge__': 1}, wallet_id='WAL001', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_cash_in_05_empty_string_wallet_id():
    result = cash_in(wallets={'WAL001': {'balance': 5000}}, wallet_id='', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_cash_in_06_missing_value_wallet_id():
    result = cash_in(wallets={'WAL001': {'balance': 5000}}, wallet_id='__missing__', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_cash_in_07_none_input_wallet_id():
    result = cash_in(wallets={'WAL001': {'balance': 5000}}, wallet_id=None, amount=1000)
    assert type(result).__name__ == 'tuple'

def test_cash_in_08_alternate_value_wallet_id():
    result = cash_in(wallets={'WAL001': {'balance': 5000}}, wallet_id='WAL001_edge', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_cash_in_09_zero_amount():
    result = cash_in(wallets={'WAL001': {'balance': 5000}}, wallet_id='WAL001', amount=0)
    assert type(result).__name__ == 'tuple'

def test_cash_in_10_one_amount():
    result = cash_in(wallets={'WAL001': {'balance': 5000}}, wallet_id='WAL001', amount=1)
    assert type(result).__name__ == 'tuple'
