from mobile_banking import cash_out
import json
import pytest


def test_cash_out_01_normal_example():
    result = cash_out(wallets={'WAL001': {'balance': 5000}}, wallet_id='WAL001', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_cash_out_02_empty_wallets():
    result = cash_out(wallets={}, wallet_id='WAL001', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_cash_out_03_none_input_wallets():
    with pytest.raises(TypeError):
        cash_out(wallets=None, wallet_id='WAL001', amount=1000)

def test_cash_out_04_unmatched_key_wallets():
    result = cash_out(wallets={'__edge__': 1}, wallet_id='WAL001', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_cash_out_05_empty_string_wallet_id():
    result = cash_out(wallets={'WAL001': {'balance': 5000}}, wallet_id='', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_cash_out_06_missing_value_wallet_id():
    result = cash_out(wallets={'WAL001': {'balance': 5000}}, wallet_id='__missing__', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_cash_out_07_none_input_wallet_id():
    result = cash_out(wallets={'WAL001': {'balance': 5000}}, wallet_id=None, amount=1000)
    assert type(result).__name__ == 'tuple'

def test_cash_out_08_alternate_value_wallet_id():
    result = cash_out(wallets={'WAL001': {'balance': 5000}}, wallet_id='WAL001_edge', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_cash_out_09_zero_amount():
    result = cash_out(wallets={'WAL001': {'balance': 5000}}, wallet_id='WAL001', amount=0)
    assert type(result).__name__ == 'tuple'

def test_cash_out_10_one_amount():
    result = cash_out(wallets={'WAL001': {'balance': 5000}}, wallet_id='WAL001', amount=1)
    assert type(result).__name__ == 'tuple'
