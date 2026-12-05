from cards import calculate_cash_advance_fee
import asyncio
import inspect


def test_calculate_cash_advance_fee_case_1():
    result = calculate_cash_advance_fee(amount=1000)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_cash_advance_fee_case_2():
    result = calculate_cash_advance_fee(amount=0)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_calculate_cash_advance_fee_case_3():
    result = calculate_cash_advance_fee(amount=1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_cash_advance_fee_case_4():
    result = calculate_cash_advance_fee(amount=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_cash_advance_fee_case_5():
    result = calculate_cash_advance_fee(amount=100)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'
