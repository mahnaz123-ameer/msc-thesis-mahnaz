from mobile_banking import check_monthly_transaction_limit
import asyncio
import inspect


def test_check_monthly_transaction_limit_case_1():
    result = check_monthly_transaction_limit(wallets={'WAL001': {'monthly_total': 10}}, wallet_id='WAL001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_check_monthly_transaction_limit_case_2():
    result = check_monthly_transaction_limit(wallets={}, wallet_id='WAL001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_check_monthly_transaction_limit_case_3():
    result = check_monthly_transaction_limit(wallets={'WAL001': {'monthly_total': 10}}, wallet_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_check_monthly_transaction_limit_case_4():
    result = check_monthly_transaction_limit(wallets={'WAL001': {'monthly_total': 10}}, wallet_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_check_monthly_transaction_limit_case_5():
    result = check_monthly_transaction_limit(wallets={'WAL001': {'monthly_total': 10}}, wallet_id='WAL001', daily_limit=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
