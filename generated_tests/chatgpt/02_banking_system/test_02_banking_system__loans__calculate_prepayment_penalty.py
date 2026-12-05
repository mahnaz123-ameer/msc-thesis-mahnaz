from loans import calculate_prepayment_penalty
import asyncio
import inspect


def test_calculate_prepayment_penalty_case_1():
    result = calculate_prepayment_penalty(outstanding=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_prepayment_penalty_case_2():
    result = calculate_prepayment_penalty(outstanding=0)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_calculate_prepayment_penalty_case_3():
    result = calculate_prepayment_penalty(outstanding=1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_prepayment_penalty_case_4():
    result = calculate_prepayment_penalty(outstanding=100)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_prepayment_penalty_case_5():
    result = calculate_prepayment_penalty(outstanding=-1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'
