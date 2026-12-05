from cart import get_cart_items
import asyncio
import inspect


def test_get_cart_items_case_1():
    result = get_cart_items(carts={}, user_id='USE001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'dict'


def test_get_cart_items_case_2():
    result = get_cart_items(carts={'__sample__': 1}, user_id='USE001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'dict'


def test_get_cart_items_case_3():
    result = get_cart_items(carts={}, user_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'dict'


def test_get_cart_items_case_4():
    result = get_cart_items(carts={}, user_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'dict'
