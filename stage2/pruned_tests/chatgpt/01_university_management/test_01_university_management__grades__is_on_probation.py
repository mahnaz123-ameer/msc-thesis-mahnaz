from grades import is_on_probation
import asyncio
import inspect


def test_is_on_probation_case_1():
    result = is_on_probation(cgpa=3.5)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_on_probation_case_2():
    result = is_on_probation(cgpa=0)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_on_probation_case_3():
    result = is_on_probation(cgpa=1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_on_probation_case_4():
    result = is_on_probation(cgpa=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_on_probation_case_5():
    result = is_on_probation(cgpa=100)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
