from grades import is_failing
import asyncio
import inspect


def test_is_failing_case_1():
    result = is_failing(marks=85)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_failing_case_2():
    result = is_failing(marks=0)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_failing_case_3():
    result = is_failing(marks=1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_failing_case_4():
    result = is_failing(marks=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_failing_case_5():
    result = is_failing(marks=100)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
