from inventory import get_total_stock
import asyncio
import inspect


def test_get_total_stock_case_1():
    result = get_total_stock(inventory={'PRO001': {}}, product_id='PRO001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_get_total_stock_case_2():
    result = get_total_stock(inventory={}, product_id='PRO001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_get_total_stock_case_3():
    result = get_total_stock(inventory={'PRO001': {}}, product_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_get_total_stock_case_4():
    result = get_total_stock(inventory={'PRO001': {}}, product_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'
