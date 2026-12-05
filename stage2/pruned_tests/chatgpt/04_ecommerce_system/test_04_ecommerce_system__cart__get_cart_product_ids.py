from cart import get_cart_product_ids
import asyncio
import inspect


def test_get_cart_product_ids_case_1():
    result = get_cart_product_ids(carts={'USE001': {}}, user_id='USE001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'


def test_get_cart_product_ids_case_2():
    result = get_cart_product_ids(carts={}, user_id='USE001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'


def test_get_cart_product_ids_case_3():
    result = get_cart_product_ids(carts={'USE001': {}}, user_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'


def test_get_cart_product_ids_case_4():
    result = get_cart_product_ids(carts={'USE001': {}}, user_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'
