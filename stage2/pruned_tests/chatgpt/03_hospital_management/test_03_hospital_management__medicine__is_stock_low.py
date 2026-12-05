from medicine import is_stock_low
import asyncio
import inspect


def test_is_stock_low_case_1():
    result = is_stock_low(inventory={'MED001': {'stock': 100, 'reorder_level': 1}}, med_id='MED001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_stock_low_case_2():
    result = is_stock_low(inventory={}, med_id='MED001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_stock_low_case_3():
    result = is_stock_low(inventory={'MED001': {'stock': 100, 'reorder_level': 1}}, med_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_stock_low_case_4():
    result = is_stock_low(inventory={'MED001': {'stock': 100, 'reorder_level': 1}}, med_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
