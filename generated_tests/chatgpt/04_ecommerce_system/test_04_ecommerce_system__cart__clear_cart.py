from cart import clear_cart
import asyncio
import inspect


def test_clear_cart_case_1():
    result = clear_cart(carts={'USE001': {}}, user_id='USE001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_clear_cart_case_2():
    result = clear_cart(carts={}, user_id='USE001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_clear_cart_case_3():
    result = clear_cart(carts={'USE001': {}}, user_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_clear_cart_case_4():
    result = clear_cart(carts={'USE001': {}}, user_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'
