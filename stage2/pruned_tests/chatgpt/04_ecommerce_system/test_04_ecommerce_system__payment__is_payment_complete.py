from payment import is_payment_complete
import asyncio
import inspect


def test_is_payment_complete_case_1():
    result = is_payment_complete(payments={'PAY001': {'status': 'active'}}, payment_id='PAY001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_payment_complete_case_2():
    result = is_payment_complete(payments={}, payment_id='PAY001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_payment_complete_case_3():
    result = is_payment_complete(payments={'PAY001': {'status': 'active'}}, payment_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_payment_complete_case_4():
    result = is_payment_complete(payments={'PAY001': {'status': 'active'}}, payment_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
