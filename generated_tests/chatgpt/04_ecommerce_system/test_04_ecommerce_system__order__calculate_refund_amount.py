from order import calculate_refund_amount
import asyncio
import inspect


def test_calculate_refund_amount_case_1():
    result = calculate_refund_amount(orders={'ORD001': {'total': 10}}, order_id='ORD001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_refund_amount_case_2():
    result = calculate_refund_amount(orders={}, order_id='ORD001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_calculate_refund_amount_case_3():
    result = calculate_refund_amount(orders={'ORD001': {'total': 10}}, order_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_calculate_refund_amount_case_4():
    result = calculate_refund_amount(orders={'ORD001': {'total': 10}}, order_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_calculate_refund_amount_case_5():
    result = calculate_refund_amount(orders={'ORD001': {'total': 10}}, order_id='ORD001', refund_policy='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'
