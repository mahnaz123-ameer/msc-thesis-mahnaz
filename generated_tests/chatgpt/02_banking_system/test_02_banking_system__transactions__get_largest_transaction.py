from transactions import get_largest_transaction
import asyncio
import inspect


def test_get_largest_transaction_case_1():
    result = get_largest_transaction(history={'ACC001': []}, account_id='ACC001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_get_largest_transaction_case_2():
    result = get_largest_transaction(history={}, account_id='ACC001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_get_largest_transaction_case_3():
    result = get_largest_transaction(history={'ACC001': []}, account_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_get_largest_transaction_case_4():
    result = get_largest_transaction(history={'ACC001': []}, account_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'
