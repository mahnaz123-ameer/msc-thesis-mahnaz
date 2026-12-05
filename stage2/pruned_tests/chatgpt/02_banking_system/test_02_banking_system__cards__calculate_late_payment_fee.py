from cards import calculate_late_payment_fee
import asyncio
import inspect


def test_calculate_late_payment_fee_case_1():
    result = calculate_late_payment_fee(outstanding=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_late_payment_fee_case_2():
    result = calculate_late_payment_fee(outstanding=0)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_late_payment_fee_case_3():
    result = calculate_late_payment_fee(outstanding=1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_late_payment_fee_case_4():
    result = calculate_late_payment_fee(outstanding=100)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_late_payment_fee_case_5():
    result = calculate_late_payment_fee(outstanding=-1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'
