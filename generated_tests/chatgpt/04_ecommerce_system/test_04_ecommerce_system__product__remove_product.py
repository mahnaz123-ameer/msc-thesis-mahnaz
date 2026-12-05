from product import remove_product
import asyncio
import inspect


def test_remove_product_case_1():
    result = remove_product(products={}, product_id='PRO001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_remove_product_case_2():
    result = remove_product(products={}, product_id='PRO001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_remove_product_case_3():
    result = remove_product(products={}, product_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_remove_product_case_4():
    result = remove_product(products={}, product_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'
