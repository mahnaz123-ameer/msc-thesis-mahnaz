from medicine import check_stock
import asyncio
import inspect


def test_check_stock_case_1():
    result = check_stock(inventory={'MED001': {'stock': 100}}, med_id='MED001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_check_stock_case_2():
    result = check_stock(inventory={}, med_id='MED001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'




