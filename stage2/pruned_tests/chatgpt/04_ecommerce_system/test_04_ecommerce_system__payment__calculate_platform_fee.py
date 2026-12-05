from payment import calculate_platform_fee
import asyncio
import inspect


def test_calculate_platform_fee_case_1():
    result = calculate_platform_fee(subtotal=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_platform_fee_case_2():
    result = calculate_platform_fee(subtotal=0)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_platform_fee_case_3():
    result = calculate_platform_fee(subtotal=1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_platform_fee_case_4():
    result = calculate_platform_fee(subtotal=100)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_platform_fee_case_5():
    result = calculate_platform_fee(subtotal=-1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'
