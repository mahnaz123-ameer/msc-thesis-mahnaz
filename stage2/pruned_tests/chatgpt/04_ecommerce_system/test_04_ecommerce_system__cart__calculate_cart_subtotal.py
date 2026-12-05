from cart import calculate_cart_subtotal
import asyncio
import inspect


def test_calculate_cart_subtotal_case_1():
    result = calculate_cart_subtotal(carts={}, user_id='USE001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_cart_subtotal_case_2():
    result = calculate_cart_subtotal(carts={'__sample__': 1}, user_id='USE001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_cart_subtotal_case_3():
    result = calculate_cart_subtotal(carts={}, user_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_cart_subtotal_case_4():
    result = calculate_cart_subtotal(carts={}, user_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'
