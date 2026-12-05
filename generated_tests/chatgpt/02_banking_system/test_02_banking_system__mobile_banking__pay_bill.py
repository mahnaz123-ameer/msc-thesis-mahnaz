from mobile_banking import pay_bill
import json
import pytest


def test_pay_bill_01_normal_example():
    result = pay_bill(wallets={'WAL001': {'balance': 5000}}, wallet_id='WAL001', biller_id='BIL001', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_pay_bill_02_empty_wallets():
    result = pay_bill(wallets={}, wallet_id='WAL001', biller_id='BIL001', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_pay_bill_03_none_input_wallets():
    with pytest.raises(TypeError):
        pay_bill(wallets=None, wallet_id='WAL001', biller_id='BIL001', amount=1000)

def test_pay_bill_04_unmatched_key_wallets():
    result = pay_bill(wallets={'__edge__': 1}, wallet_id='WAL001', biller_id='BIL001', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_pay_bill_05_empty_string_wallet_id():
    result = pay_bill(wallets={'WAL001': {'balance': 5000}}, wallet_id='', biller_id='BIL001', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_pay_bill_06_missing_value_wallet_id():
    result = pay_bill(wallets={'WAL001': {'balance': 5000}}, wallet_id='__missing__', biller_id='BIL001', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_pay_bill_07_none_input_wallet_id():
    result = pay_bill(wallets={'WAL001': {'balance': 5000}}, wallet_id=None, biller_id='BIL001', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_pay_bill_08_alternate_value_wallet_id():
    result = pay_bill(wallets={'WAL001': {'balance': 5000}}, wallet_id='WAL001_edge', biller_id='BIL001', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_pay_bill_09_empty_string_biller_id():
    result = pay_bill(wallets={'WAL001': {'balance': 5000}}, wallet_id='WAL001', biller_id='', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_pay_bill_10_missing_value_biller_id():
    result = pay_bill(wallets={'WAL001': {'balance': 5000}}, wallet_id='WAL001', biller_id='__missing__', amount=1000)
    assert type(result).__name__ == 'tuple'
