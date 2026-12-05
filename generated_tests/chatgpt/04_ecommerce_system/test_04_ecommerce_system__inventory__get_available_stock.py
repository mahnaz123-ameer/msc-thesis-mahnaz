from inventory import get_available_stock
import asyncio
import inspect


def test_get_available_stock_case_1():
    result = get_available_stock(inventory={'PRO001': {}}, reservations={'PRO001': {}}, product_id='PRO001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_get_available_stock_case_2():
    result = get_available_stock(inventory={}, reservations={'PRO001': {}}, product_id='PRO001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_get_available_stock_case_3():
    result = get_available_stock(inventory={'PRO001': {}}, reservations={}, product_id='PRO001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_get_available_stock_case_4():
    result = get_available_stock(inventory={'PRO001': {}}, reservations={'PRO001': {}}, product_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_get_available_stock_case_5():
    result = get_available_stock(inventory={'PRO001': {}}, reservations={'PRO001': {}}, product_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'
