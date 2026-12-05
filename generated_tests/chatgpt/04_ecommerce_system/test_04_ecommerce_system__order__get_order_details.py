from order import get_order_details
import asyncio
import inspect


def test_get_order_details_case_1():
    result = get_order_details(orders={}, order_id='ORD001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_get_order_details_case_2():
    result = get_order_details(orders={'__sample__': 1}, order_id='ORD001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_get_order_details_case_3():
    result = get_order_details(orders={}, order_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_get_order_details_case_4():
    result = get_order_details(orders={}, order_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'
