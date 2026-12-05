from fees import calculate_late_fine
import asyncio
import inspect


def test_calculate_late_fine_case_1():
    result = calculate_late_fine(days_late=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_late_fine_case_2():
    result = calculate_late_fine(days_late=0)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_late_fine_case_3():
    result = calculate_late_fine(days_late=1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_late_fine_case_4():
    result = calculate_late_fine(days_late=100)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_late_fine_case_5():
    result = calculate_late_fine(days_late=-1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'
