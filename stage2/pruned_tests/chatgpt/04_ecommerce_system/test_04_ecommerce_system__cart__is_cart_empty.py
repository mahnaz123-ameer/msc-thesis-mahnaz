from cart import is_cart_empty
import asyncio
import inspect


def test_is_cart_empty_case_1():
    result = is_cart_empty(carts={'USE001': []}, user_id='USE001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_cart_empty_case_2():
    result = is_cart_empty(carts={}, user_id='USE001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_cart_empty_case_3():
    result = is_cart_empty(carts={'USE001': []}, user_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_cart_empty_case_4():
    result = is_cart_empty(carts={'USE001': []}, user_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
