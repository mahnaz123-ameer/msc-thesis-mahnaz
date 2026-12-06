from order import count_orders_by_payment_method
import asyncio
import inspect


def test_count_orders_by_payment_method_case_1():
    result = count_orders_by_payment_method(orders={'ORD001': {'payment_method': 'card'}})
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'dict'


def test_count_orders_by_payment_method_case_2():
    result = count_orders_by_payment_method(orders={})
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'dict'
