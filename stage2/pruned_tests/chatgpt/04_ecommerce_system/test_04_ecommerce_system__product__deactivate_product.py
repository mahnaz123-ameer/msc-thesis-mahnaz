from product import deactivate_product
import asyncio
import inspect


def test_deactivate_product_case_1():
    result = deactivate_product(products={'PRO001': {'active': False}}, product_id='PRO001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_deactivate_product_case_2():
    result = deactivate_product(products={}, product_id='PRO001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_deactivate_product_case_3():
    result = deactivate_product(products={'PRO001': {'active': False}}, product_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_deactivate_product_case_4():
    result = deactivate_product(products={'PRO001': {'active': False}}, product_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'
