from mobile_banking import get_wallet_balance
import asyncio
import inspect


def test_get_wallet_balance_case_1():
    result = get_wallet_balance(wallets={'WAL001': {'balance': 5000}}, wallet_id='WAL001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_get_wallet_balance_case_2():
    result = get_wallet_balance(wallets={}, wallet_id='WAL001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_get_wallet_balance_case_3():
    result = get_wallet_balance(wallets={'WAL001': {'balance': 5000}}, wallet_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_get_wallet_balance_case_4():
    result = get_wallet_balance(wallets={'WAL001': {'balance': 5000}}, wallet_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'
