from account import is_account_active
import asyncio
import inspect


def test_is_account_active_case_1():
    result = is_account_active(accounts={'ACC001': {'active': 'sample'}}, account_id='ACC001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_is_account_active_case_2():
    result = is_account_active(accounts={}, account_id='ACC001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_account_active_case_3():
    result = is_account_active(accounts={'ACC001': {'active': 'sample'}}, account_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_account_active_case_4():
    result = is_account_active(accounts={'ACC001': {'active': 'sample'}}, account_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
