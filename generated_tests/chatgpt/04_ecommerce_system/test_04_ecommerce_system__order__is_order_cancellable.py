from order import is_order_cancellable
import asyncio
import inspect


def test_is_order_cancellable_case_1():
    result = is_order_cancellable(orders={'ORD001': {'status': 'shipped'}}, order_id='ORD001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_order_cancellable_case_2():
    result = is_order_cancellable(orders={}, order_id='ORD001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_order_cancellable_case_3():
    result = is_order_cancellable(orders={'ORD001': {'status': 'shipped'}}, order_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_order_cancellable_case_4():
    result = is_order_cancellable(orders={'ORD001': {'status': 'shipped'}}, order_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
