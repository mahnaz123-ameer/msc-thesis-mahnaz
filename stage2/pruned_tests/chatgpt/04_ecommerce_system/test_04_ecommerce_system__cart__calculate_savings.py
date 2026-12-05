from cart import calculate_savings
import asyncio
import inspect


def test_calculate_savings_case_1():
    result = calculate_savings(carts={}, user_id='USE001', original_prices={'OP001': 250})
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_savings_case_2():
    result = calculate_savings(carts={'__sample__': 1}, user_id='USE001', original_prices={'OP001': 250})
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_savings_case_3():
    result = calculate_savings(carts={}, user_id='', original_prices={'OP001': 250})
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_savings_case_4():
    result = calculate_savings(carts={}, user_id='__missing__', original_prices={'OP001': 250})
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_savings_case_5():
    result = calculate_savings(carts={}, user_id='USE001', original_prices={})
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'
