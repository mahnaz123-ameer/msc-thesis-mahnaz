from grades import is_passing
import asyncio
import inspect


def test_is_passing_case_1():
    result = is_passing(marks=85)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_passing_case_2():
    result = is_passing(marks=0)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_passing_case_3():
    result = is_passing(marks=1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_passing_case_4():
    result = is_passing(marks=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_passing_case_5():
    result = is_passing(marks=100)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
