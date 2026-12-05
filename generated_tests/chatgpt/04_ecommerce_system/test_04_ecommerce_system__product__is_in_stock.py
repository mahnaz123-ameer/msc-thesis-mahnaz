from product import is_in_stock
import asyncio
import inspect


def test_is_in_stock_case_1():
    result = is_in_stock(products={'PRO001': {'stock': 100}}, product_id='PRO001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_in_stock_case_2():
    result = is_in_stock(products={}, product_id='PRO001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_in_stock_case_3():
    result = is_in_stock(products={'PRO001': {'stock': 100}}, product_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_in_stock_case_4():
    result = is_in_stock(products={'PRO001': {'stock': 100}}, product_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
