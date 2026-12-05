from payment import apply_wallet_balance
import asyncio
import inspect


def test_apply_wallet_balance_case_1():
    result = apply_wallet_balance(wallets={'USE001': 0}, user_id='USE001', amount=1000)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_apply_wallet_balance_case_2():
    result = apply_wallet_balance(wallets={}, user_id='USE001', amount=1000)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_apply_wallet_balance_case_3():
    result = apply_wallet_balance(wallets={'USE001': 0}, user_id='', amount=1000)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_apply_wallet_balance_case_4():
    result = apply_wallet_balance(wallets={'USE001': 0}, user_id='__missing__', amount=1000)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_apply_wallet_balance_case_5():
    result = apply_wallet_balance(wallets={'USE001': 0}, user_id='USE001', amount=0)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'
