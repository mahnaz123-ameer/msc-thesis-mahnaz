from account import check_minimum_balance
import asyncio
import inspect


def test_check_minimum_balance_case_1():
    result = check_minimum_balance(accounts={'ACC001': {'balance': 5000, 'type': 'standard'}}, account_id='ACC001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_check_minimum_balance_case_2():
    result = check_minimum_balance(accounts={}, account_id='ACC001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_check_minimum_balance_case_3():
    result = check_minimum_balance(accounts={'ACC001': {'balance': 5000, 'type': 'standard'}}, account_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_check_minimum_balance_case_4():
    result = check_minimum_balance(accounts={'ACC001': {'balance': 5000, 'type': 'standard'}}, account_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
