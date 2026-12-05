from fees import get_total_collected
import asyncio
import inspect


def test_get_total_collected_case_1():
    result = get_total_collected(payments={'PAY001': {'1': 10}}, semester=1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_get_total_collected_case_2():
    result = get_total_collected(payments={}, semester=1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_get_total_collected_case_3():
    result = get_total_collected(payments={'PAY001': {'1': 10}}, semester=0)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_get_total_collected_case_4():
    result = get_total_collected(payments={'PAY001': {'1': 10}}, semester=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_get_total_collected_case_5():
    result = get_total_collected(payments={'PAY001': {'1': 10}}, semester=100)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'
