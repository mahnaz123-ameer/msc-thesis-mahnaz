from inventory import get_stock_in_warehouse
import asyncio
import inspect


def test_get_stock_in_warehouse_case_1():
    result = get_stock_in_warehouse(inventory={'PRO001': {}}, product_id='PRO001', warehouse_id='WAR001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_get_stock_in_warehouse_case_2():
    result = get_stock_in_warehouse(inventory={}, product_id='PRO001', warehouse_id='WAR001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_get_stock_in_warehouse_case_3():
    result = get_stock_in_warehouse(inventory={'PRO001': {}}, product_id='', warehouse_id='WAR001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_get_stock_in_warehouse_case_4():
    result = get_stock_in_warehouse(inventory={'PRO001': {}}, product_id='__missing__', warehouse_id='WAR001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_get_stock_in_warehouse_case_5():
    result = get_stock_in_warehouse(inventory={'PRO001': {}}, product_id='PRO001', warehouse_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'
