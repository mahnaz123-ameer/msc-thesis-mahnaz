from loans import is_ltv_acceptable
import asyncio
import inspect


def test_is_ltv_acceptable_case_1():
    result = is_ltv_acceptable(ltv_ratio=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_ltv_acceptable_case_2():
    result = is_ltv_acceptable(ltv_ratio=0)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_ltv_acceptable_case_3():
    result = is_ltv_acceptable(ltv_ratio=1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_ltv_acceptable_case_4():
    result = is_ltv_acceptable(ltv_ratio=100)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_ltv_acceptable_case_5():
    result = is_ltv_acceptable(ltv_ratio=-1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
