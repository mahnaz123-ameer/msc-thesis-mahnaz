from transactions import get_transaction_history
import asyncio
import inspect


def test_get_transaction_history_case_1():
    result = get_transaction_history(history={}, account_id='ACC001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'


def test_get_transaction_history_case_2():
    result = get_transaction_history(history={'__sample__': 1}, account_id='ACC001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'


def test_get_transaction_history_case_3():
    result = get_transaction_history(history={}, account_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'


def test_get_transaction_history_case_4():
    result = get_transaction_history(history={}, account_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'
