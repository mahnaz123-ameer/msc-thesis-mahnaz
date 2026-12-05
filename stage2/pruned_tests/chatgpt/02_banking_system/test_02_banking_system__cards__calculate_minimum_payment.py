from cards import calculate_minimum_payment
import asyncio
import inspect


def test_calculate_minimum_payment_case_1():
    result = calculate_minimum_payment(outstanding=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_minimum_payment_case_2():
    result = calculate_minimum_payment(outstanding=0)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_minimum_payment_case_3():
    result = calculate_minimum_payment(outstanding=1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_minimum_payment_case_4():
    result = calculate_minimum_payment(outstanding=100)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_minimum_payment_case_5():
    result = calculate_minimum_payment(outstanding=-1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'
