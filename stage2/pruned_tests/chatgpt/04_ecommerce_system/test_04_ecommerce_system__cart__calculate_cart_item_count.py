from cart import calculate_cart_item_count
import asyncio
import inspect


def test_calculate_cart_item_count_case_1():
    result = calculate_cart_item_count(carts={}, user_id='USE001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_cart_item_count_case_2():
    result = calculate_cart_item_count(carts={'__sample__': 1}, user_id='USE001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_cart_item_count_case_3():
    result = calculate_cart_item_count(carts={}, user_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_cart_item_count_case_4():
    result = calculate_cart_item_count(carts={}, user_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'
