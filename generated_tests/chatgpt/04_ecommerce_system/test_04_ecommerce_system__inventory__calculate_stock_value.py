from inventory import calculate_stock_value
import asyncio
import inspect


def test_calculate_stock_value_case_1():
    result = calculate_stock_value(inventory={'PRO001': {}}, product_id='PRO001', unit_cost=250)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_stock_value_case_2():
    result = calculate_stock_value(inventory={}, product_id='PRO001', unit_cost=250)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_stock_value_case_3():
    result = calculate_stock_value(inventory={'PRO001': {}}, product_id='', unit_cost=250)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_stock_value_case_4():
    result = calculate_stock_value(inventory={'PRO001': {}}, product_id='__missing__', unit_cost=250)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_stock_value_case_5():
    result = calculate_stock_value(inventory={'PRO001': {}}, product_id='PRO001', unit_cost=0)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'
