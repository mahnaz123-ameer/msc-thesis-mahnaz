from order import has_order_been_delivered
import asyncio
import inspect


def test_has_order_been_delivered_case_1():
    result = has_order_been_delivered(orders={'ORD001': {'status': 'active'}}, order_id='ORD001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_has_order_been_delivered_case_2():
    result = has_order_been_delivered(orders={}, order_id='ORD001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_has_order_been_delivered_case_3():
    result = has_order_been_delivered(orders={'ORD001': {'status': 'active'}}, order_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_has_order_been_delivered_case_4():
    result = has_order_been_delivered(orders={'ORD001': {'status': 'active'}}, order_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
