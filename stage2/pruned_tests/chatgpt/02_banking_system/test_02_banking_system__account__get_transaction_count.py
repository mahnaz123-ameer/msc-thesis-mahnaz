from account import get_transaction_count
import asyncio
import inspect


def test_get_transaction_count_case_1():
    result = get_transaction_count(accounts={'ACC001': {'transactions': []}}, account_id='ACC001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_get_transaction_count_case_2():
    result = get_transaction_count(accounts={}, account_id='ACC001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_get_transaction_count_case_3():
    result = get_transaction_count(accounts={'ACC001': {'transactions': []}}, account_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_get_transaction_count_case_4():
    result = get_transaction_count(accounts={'ACC001': {'transactions': []}}, account_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'
