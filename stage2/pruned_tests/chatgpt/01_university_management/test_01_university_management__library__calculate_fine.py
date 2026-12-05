from library import calculate_fine
import asyncio
import inspect


def test_calculate_fine_case_1():
    result = calculate_fine(days_overdue=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_fine_case_2():
    result = calculate_fine(days_overdue=0)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_fine_case_3():
    result = calculate_fine(days_overdue=1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_fine_case_4():
    result = calculate_fine(days_overdue=100)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_fine_case_5():
    result = calculate_fine(days_overdue=-1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'
