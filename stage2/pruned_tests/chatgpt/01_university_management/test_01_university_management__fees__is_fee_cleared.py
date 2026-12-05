from fees import is_fee_cleared
import asyncio
import inspect


def test_is_fee_cleared_case_1():
    result = is_fee_cleared(total_fee=50, amount_paid=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_fee_cleared_case_2():
    result = is_fee_cleared(total_fee=0, amount_paid=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_fee_cleared_case_3():
    result = is_fee_cleared(total_fee=1, amount_paid=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_fee_cleared_case_4():
    result = is_fee_cleared(total_fee=10, amount_paid=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_fee_cleared_case_5():
    result = is_fee_cleared(total_fee=100, amount_paid=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
