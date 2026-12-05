from courses import is_credit_limit_exceeded
import asyncio
import inspect


def test_is_credit_limit_exceeded_case_1():
    result = is_credit_limit_exceeded(total_credits=3)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_credit_limit_exceeded_case_2():
    result = is_credit_limit_exceeded(total_credits=0)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_credit_limit_exceeded_case_3():
    result = is_credit_limit_exceeded(total_credits=1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_credit_limit_exceeded_case_4():
    result = is_credit_limit_exceeded(total_credits=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_credit_limit_exceeded_case_5():
    result = is_credit_limit_exceeded(total_credits=100)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
