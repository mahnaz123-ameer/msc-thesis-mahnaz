from transactions import get_last_n_transactions
import asyncio
import inspect


def test_get_last_n_transactions_case_1():
    result = get_last_n_transactions(history={'ACC001': []}, account_id='ACC001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'


def test_get_last_n_transactions_case_2():
    result = get_last_n_transactions(history={}, account_id='ACC001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'


def test_get_last_n_transactions_case_3():
    result = get_last_n_transactions(history={'ACC001': []}, account_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'


def test_get_last_n_transactions_case_4():
    result = get_last_n_transactions(history={'ACC001': []}, account_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'


def test_get_last_n_transactions_case_5():
    result = get_last_n_transactions(history={'ACC001': []}, account_id='ACC001', n=5)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'
