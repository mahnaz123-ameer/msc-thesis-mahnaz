from account import is_account_frozen
import asyncio
import inspect


def test_is_account_frozen_case_1():
    result = is_account_frozen(accounts={'ACC001': {'frozen': 'sample'}}, account_id='ACC001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_is_account_frozen_case_2():
    result = is_account_frozen(accounts={}, account_id='ACC001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_account_frozen_case_3():
    result = is_account_frozen(accounts={'ACC001': {'frozen': 'sample'}}, account_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_account_frozen_case_4():
    result = is_account_frozen(accounts={'ACC001': {'frozen': 'sample'}}, account_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
