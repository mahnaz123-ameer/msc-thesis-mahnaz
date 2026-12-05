from account import get_account_type
import asyncio
import inspect


def test_get_account_type_case_1():
    result = get_account_type(accounts={'ACC001': {'type': 'standard'}}, account_id='ACC001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_get_account_type_case_2():
    result = get_account_type(accounts={}, account_id='ACC001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_get_account_type_case_3():
    result = get_account_type(accounts={'ACC001': {'type': 'standard'}}, account_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_get_account_type_case_4():
    result = get_account_type(accounts={'ACC001': {'type': 'standard'}}, account_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'
