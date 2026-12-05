from mobile_banking import calculate_payment_convenience_fee
import asyncio
import inspect


def test_calculate_payment_convenience_fee_case_1():
    result = calculate_payment_convenience_fee(amount=1000)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_payment_convenience_fee_case_2():
    result = calculate_payment_convenience_fee(amount=0)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_calculate_payment_convenience_fee_case_3():
    result = calculate_payment_convenience_fee(amount=1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_payment_convenience_fee_case_4():
    result = calculate_payment_convenience_fee(amount=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_payment_convenience_fee_case_5():
    result = calculate_payment_convenience_fee(amount=100)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'
